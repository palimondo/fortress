# Cold read: arrays chunk

Read with `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md` and the skill's `references/` (not `revival-changes.md` or `sources.md`) only. All 25 entries are facts.

## F-81

- **Established:** In the interpreter's library, wherever a type has two declarations whose domains overlap without one being more specific (a pair the Meet Rule governs), the library also declares a third one at their meet. This includes symbolic operators. `String`'s juxtaposition is not written as functional methods of `String`; it is three top-level operators. The same holds for `||`, `|||`, `//` and `///`, because a pair of functional methods `(a:Any, self)` and `(self, b:Any)` has a shape the specification forbids.
- **Conditions:** Only pairs inside one type, and only pairs the compiled checker checks. Walk is not mentioned.
- **Consequence:** A library type that has two overlapping methods needs a declaration at their meet. If two functional methods would have `self` at different positions, write them as top-level operators instead.
- **Evidence:** `tests/LibraryMeetDeclarations.fss`; for the symbolic operators, the distance stage finds no error in the library (F-53). Detail: `compile-ladder/rung-library-meets/REPORT.md` section 1.
- **Could not resolve:**
  - "two functional methods with `self` at different positions have no meet": unclear wording. Their domains do meet, at `(String, String)`. Read literally, the sentence is false. It probably means that no functional method can be declared on that meet, or that the specification forbids the pair. The next sentence suggests the second reading, but the two sentences give different reasons.
  - "every Meet Rule pair inside one type that the compiled checker checks": unclear wording. It does not say which pairs the checker leaves unchecked, given that it "checks every operator". It also does not say whether "inside one type" covers inherited members. `interpreter.md` speaks of "a type that provides both".
  - The entry does not name the three juxtaposition operators. I assume `(Any, String)`, `(String, String)` and `(String, Any)`, as in F-276.

## F-82

- **Established:** For each Meet Rule pair of the range types that the compiled checker checks, the interpreter's library declares a method on the meet, and each declared type matches what its body returns. These meets include `CAP` (intersection, I assume) at each rank, where rank is the number of dimensions. They also include an abstract `IN` on `FullRange`, which lets a numeral `IN` a `#` or `:` range type-check. `Indexed`'s three subscripts need no meet in the ranges, because their index parameter is bounded by `Index`, which the ranges exclude.
- **Conditions:** Range types only; only pairs the compiled checker checks.
- **Consequence:** A new overlapping method pair on a range type needs a meet declaration whose declared type matches its body. Subscripts bounded by `Index` need none.
- **Evidence:** `tests/RangeDeclarations.fss`. Detail: `compile-ladder/rung-range-meets/REPORT.md` section 1.
- **Could not resolve:**
  - "`Indexed`'s three subscripts": a library concept I lack. Which three subscripts these are (by index, by range, and what else?) is not in the skill.
  - "Their declared types match what their bodies answer": unclear wording. "Their" could mean the meet methods or all the range types' methods.
  - `CAP`: an operator name that the skill does not define. I read it as ∩.

## F-83

- **Established:**
  - The trait `String` is declared in `FortressLibrary`. The string objects and their traits are in `String.fss` (`CatString`, `SubString` and others) and `FlatString.fss`.
  - `String`'s api matches its component.
  - `FlatString`'s api uses its component's header (`extends { String, DelegatedIndexed[\Char, ZZ32\] }`) and declares no `opr ||(a:FlatString, self)`.
  - `left` and `right` return `Just(c)`, typed `Maybe[\Char\]`, which implements P-53.
  - `FlatString.rangeContains` finds the character at any index in the range, not only at its first occurrence. `CatString.rangeContains` and `SubString`'s `IN` go through it.
  - A library bug (R-609): an implicit strided subscript `[:b:c]` is completed by counting back from `b` in steps of `c`. The specification completes it as `l:b:c`. An `XXX` test asserts the specification's answer.
- **Conditions:** The interpreter's library. The entry does not say whether the strided-subscript bug is limited to strings.
- **Consequence:**
  - Expect `Maybe[\Char\]` from `left` and `right`.
  - `rangeContains` and `IN` can be relied on for later occurrences.
  - Do not rely on `[:b:c]` matching the specification until R-609 is fixed.
- **Evidence:**
  - `tests/StringPieces.fss` asserts `left` and `right`, and `rangeContains`/`IN` on a later occurrence, in all three string objects.
  - `tests/XXXSubscriptImplicitStridedRange.fss` holds the specification's answer for `[:b:c]`.
  - Detail: three reports, by section.
- **Could not resolve:**
  - "`l`" in `l:b:c`: undefined. I assume the lowest index.
  - "and no `opr ||(a:FlatString, self)` (F-259)": unclear wording. It does not say whether the component declares that operator and the api leaves it out, or whether neither declares it.
  - `left` and `right`: library concepts I lack. I assume the first and last character. What they return for an empty string is not stated.
  - The `[:b:c]` sentence: unclear scope. It sits in a `String` entry, but the test name is generic. I cannot tell whether every indexed type has the bug.
  - The entry holds several subjects: where things are declared, api headers, `left`/`right`, `rangeContains`, and the subscript bug.

## F-84

- **Established:**
  - In the interpreter's library, these type parameters appear only in the result type and have no bound, as the team wrote them:
    - the type parameter of `fail`;
    - the type parameter of `builtinPrimitive`;
    - the type parameter of `List`'s comprehension operator `BIG <|[\T\]|>`.
  - Under P-48, such a parameter becomes the intersection of its upper bounds, narrowed by the expected type. Where `()` is expected, it is `()`.
  - The compiler's prelude has instead `fail(s: String): Zilch`, a declared bottom result type. The one library does not have to follow that form, for three reasons:
    - Fortress's later definition makes `Bottom` impossible to write in a program, and binds an unfixed parameter by P-48's rule.
    - Walk cannot evaluate `Zilch`.
    - A review ruled so.
  - `MatchFailure` extends `UncheckedException`.
- **Conditions:** The one library and the interpreter's library. The prelude keeps its `Zilch` form until the switch-over.
- **Consequence:**
  - Do not bound these parameters.
  - Do not port `Zilch` into the one library.
  - Rely on the expected type, or write the static argument (`library.md`: `fail[\ZZ32\]`).
- **Evidence:**
  - Under walk, `tests/NumberOrderListDeclarations.fss`.
  - For the team's later definition: the 2012 Types chapter, and POPL 2019 (`research/extracts/ParkPOPL2019.txt`).
  - Detail: `rung-number-order-slips/REPORT.md` sections 1 and 4, and `reviews/foundations/judgement.md` section 3.
- **Could not resolve:**
  - "By the foundations review's ruling": unclear wording. I cannot tell whether this ruling is the curator's decision (a POSITIONS entry) or a review's opinion. That decides whether a worker must follow it.
  - "the 2012 Types chapter": unclear wording. I cannot tell whether this is the specification's chapter on types (which version or file) or a chapter of another document.
  - "`MatchFailure` is an unchecked exception": unclear wording. The entry does not connect it to `fail` or to the comprehension operator, so I cannot tell why it belongs here.
  - `Zilch`: the entry glosses it as "a declared bottom result". That is enough to read the entry. `Bottom` is in the skill.

## F-89

- **Established:**
  - The one library has bounded range kinds at ranks 2 and 3. `BoundedRange2D` and `BoundedRange3D` each extend both `Range2D`/`Range3D` and `BoundedRange`. The left, right and full kinds extend them.
  - The generic range traits declare `CMP`, `FORWARD_CMP` and the compact kinds' size as abstract. The `ZZ32` kinds at ranks 1 to 3 define them.
  - `#0`, `#(0,n)` and `#(0,n,m)` are empty ranges.
- **Conditions:** The one library; ranks 2 and 3 for the bounded kinds, ranks 1 to 3 for the definitions. The rank-3 empty range is measured, not tested.
- **Consequence:** A new range kind at rank 2 or 3 should sit under `BoundedRange2D`/`3D` and define `CMP`, `FORWARD_CMP` and the size. Do not count on a test to catch a regression in `#(0,n,m)`.
- **Evidence:**
  - `tests/RangeKindBodies.fss` (the comparisons and `#0`).
  - `tests/RangeDeclarations.fss` (`|#(0,3)|` is 0).
  - `#(0,n,m)` only by "the rung's skeptic".
  - Detail: `rung-range-types/REPORT.md` sections 1 and 8.
- **Could not resolve:**
  - "kinds", including "left, right and full kinds", "compact kinds" and "bounded kinds": a library concept I lack, and I could not find it in the skill. From F-170 I can guess that `#` and `:` forms exist. I cannot tell what makes a range left, right, full, compact or bounded.
  - `FORWARD_CMP`: a library concept I lack, not in the skill. `CMP` I take from F-92 to be a comparison that returns a comparison value.
  - "the rung's skeptic": project process words not in the skill. "rung" appears only in paths and test names. "skeptic" is never defined.
  - "have bounded kinds" in the title: unclear wording. It could mean that these ranges now have a bounded variant, or that all their kinds are bounded.

## F-90

- **Established:** In the interpreter's library, these items are written so that the compiled checker accepts them:
  - `__DefaultVector`, `__DefaultMatrix` and `TransposedMatrix` declare the array element bound.
  - `__immutableFactory1` returns `ImmutableArray1`, and its branch for lowest index 0 is cast to that type.
  - `__ImmutableSubArray1` has no `put`.
  - `Matrix.mul` runs its two parallel calls in a `do … also do … end` block typed `()`.
  - `TransposedMatrix`'s `add`, `subtract` and `negate` call `Matrix`'s operators.

  Separately, `QQ`'s `ceiling` and `truncate` raise `DivisionByZero` at +∞, −∞ and 0/0, which is P-54's present rule.
- **Conditions:** The interpreter's library. Walk values are tested; the element bound is not.
- **Consequence:** These forms are the accepted ones, so do not undo them. A regression of the element bound would go unnoticed by tests.
- **Evidence:**
  - The distance stage reports no error site in them (F-53).
  - `tests/TransposedMatrixAndFreeze.fss` checks `mul`, `replica`, `freeze`, the sub-array and the transposed arithmetic.
  - `tests/NumberOrderListDeclarations.fss` checks the `QQ` case.
  - Detail: `rung-library-slips/REPORT.md` sections 1 and 6.
- **Could not resolve:**
  - The `QQ` sentence: unclear wording. It is a different subject (rational rounding) inside an array entry, and the title does not cover it.
  - "+∞, −∞ and 0/0" as values of `QQ`: a language concept I lack. The skill does not say that `QQ` has infinities or an indeterminate value.
  - "P-54's present rule": unclear wording. "present" suggests the rule is interim, but the entry does not say what would replace it.
  - "the distance has no site in them": jargon. I infer it means no error in the distance stage's table falls in these declarations.
  - "its two parallel calls": the entry does not say which calls these are. That is not needed to act.

## F-91

- **Established:**
  - In the one library, `narrowToRange` and its bounds check are declared on each `ZZ32` range kind at ranks 1 to 3. Each kind also declares the meet with an `OpenRange`, which the compiled checker requires.
  - The checks have a separate name per rank (`checkSelection`, `checkSelection2D`, `checkSelection3D`), because walk refuses overloads of one name over two instantiations of `Range` (R-416).
  - At ranks 2 and 3, the check, and so arrays' range subscripts, implement P-52: containment is checked corner by corner.
- **Conditions:** The `ZZ32` kinds, ranks 1 to 3. The per-rank names exist because of a walk limit.
- **Consequence:** Do not merge the checks into one overloaded name while R-416 stands. A new range kind needs its own `narrowToRange` and its meet with `OpenRange`.
- **Evidence:** `tests/RangeNarrowKinds.fss`. Detail: `rung-range-kinds/REPORT.md` section 1.
- **Could not resolve:**
  - `narrowToRange`: a library concept I lack. I guess that it narrows an open or partial range to concrete bounds.
  - "the meet with an `OpenRange`": unclear wording. I cannot tell which pair of declarations this meet resolves. Presumably the kind's `narrowToRange` and one taking an `OpenRange`, but the entry does not say.
  - "range kinds": as in F-89.

## F-92

- **Established:**
  - The one library orders pairs and triples whose elements are bounded by `StandardPartialOrder`. It also defines `CMP` and `LEXICO` on comparison values, following the specification.
  - Walk refuses at the call a tuple that has an element of another type, even when earlier elements already decide, as in `(1,()) < (2,())`. It also refuses numbers of two different run-time types at one position, because it takes their join (R-1211).
  - `CMP` agrees with `<`.
  - If the deciding elements are unordered, `<` gives `false` and `CMP` gives `Unordered`.
  - Combining with `LEXICO` at `Unordered`: a total comparison stays itself, and `EqualTo` becomes `Unordered`.
- **Conditions:** Pairs and triples only. Walk's refusals happen at run time.
- **Consequence:**
  - Do not compare tuples with mixed or non-ordered element types under walk.
  - Give both tuples the same declared element types.
  - Expect `false` or `Unordered` for unordered deciding elements.
- **Evidence:**
  - `tests/TupleOrder*`, `tests/LexicoUnorderedWalk.fss` and `tests/TupleOrderMixedRefused.fss`.
  - `Specification/advanced-lib/comparison.tex`, "Top-level Total Comparison Values".
  - `Library/FortressLibrary.fss`.
  - Detail: two reports.
- **Could not resolve:**
  - "an element of another type": unclear wording. I read "another" as "a type not bounded by `StandardPartialOrder`", but it could mean "a type different from the other tuple's element".
  - "Operands declared with one type convert and compare": unclear wording. Walk has no static types, so I cannot tell what "declared" means here: a variable's declared type, or a numeral's conversion.
  - "`LEXICO` at `Unordered`": unclear wording. It does not say which operand is `Unordered`. I read it as the right operand. What `Unordered LEXICO x` gives is not stated.
  - "a total comparison": a language concept I lack. I cannot tell whether `EqualTo` counts as total (the sentence treats it apart).

## F-93

- **Established:**
  - The one library's `Generator` computes a generator's size by counting, as a default. A type that defines its own `|self|` keeps that definition.
  - The relational predicate behind `increasing` reads neither a size nor an index.
  - `Indexed`'s default index-value pairs keep the value's own indices.
  - Two results now differ from the team's library: `increasing((0#4).reverse)` is `false`, where it was `true`; and the default pairs of a value indexed from 5 start at 5, not 0.
- **Conditions:** This is a worker's design choice, not a curator decision. It is built at the default of a judgement document.
- **Consequence:** Expect these two answers. Override `|self|` for a cheaper size. Whether a later worker may change the design is unclear, because it is not a curator decision.
- **Evidence:**
  - `tests/GeneratorSize.fss`, `tests/RelationalPredicateTargets.fss` and `tests/IndexValuePairsDefault.fss`.
  - Detail: `rung-generator-size/REPORT.md` sections 1 and 6.
  - `reviews/generator-size-judgement.md`.
- **Could not resolve:**
  - "built at the default of the generator-size judgement, ways 1, 3 and 6": unclear wording. I cannot tell what "the default" of a judgement is, or whether ways 1, 3 and 6 are three combined options or three alternatives.
  - "report section 1": unclear wording. I cannot tell which report this is, presumably the one under Detail.
  - "a worker's choice": unclear wording. It does not say whether the choice binds later work.
  - `increasing`: a library concept I lack. I take it to be a predicate on a generator's order.

## F-276

- **Established:** In the interpreter's library, `||`, `|||`, `//` and `///` on `String` are each three top-level operators, at `(Any, String)`, `(String, String)` and `(String, Any)`, declared in `FortressLibrary.fsi`. The `(String, String)` `||` reaches the string objects' own `||` through a `typecase`. Under walk, a program's own trait that has a functional `||`, `|||`, `//` or `///` and can meet `String` needs either `excludes { String }` or a meet declaration. Walk only checks this when it analyses the library again, that is, on a cold cache (R-342).
- **Conditions:** The refusal is seen only on a cold cache.
- **Consequence:** A program's trait with such an operator must exclude `String` or declare the meet. Test it with a cold cache.
- **Evidence:** `tests/StringConcatenationFamiliesWalk.fss`, the distance stage, and `tests/XXXFunctionalMethodMeetOperator.fss`. Detail: `rung-symbolic-library/REPORT.md` sections 1, 3 and 4.
- **Could not resolve:**
  - `tests/XXXFunctionalMethodMeetOperator.fss`: unclear wording. The entry does not say which defect this `XXX` test records: walk's missing refusal of R-611, or something else.
  - "that can meet `String`": I read it as "does not exclude `String`". Clear enough.

## F-278

- **Established:**
  - The library's subscripts over a generic index type are valid overloads at every instance. The index parameter is bounded by `Index`, which `ZZ32` extends and the ranges exclude.
  - A tuple of `Index` types is an `Index` and not an `Object`, on both paths. `()` is not an `Index`. A declared type that extends only `Index` is an `Object`.
  - Both paths resolve the trait `Index` by its qualified name. Walk refuses a program's top-level type named `Index` or `Indexed`.
  - A program's generic over an indexed type's index parameter must bound it by `Index` for the compiled checker.
  - A numeral at `Index` defaults to `ZZ32`.
  - The compiled checker refuses a tuple expression passed to a function over `Index` (R-805).
  - Walk loads a function over `Index` beside one over a tuple type whose elements neither lie below nor exclude `Index`, which the checker refuses (R-806).
- **Conditions:** Both paths, except where the entry names one path.
- **Consequence:**
  - Bound index parameters by `Index`.
  - Do not name a type `Index` or `Indexed`.
  - Do not pass tuple expressions to `Index` functions on the compiled path.
  - Do not rely on walk to catch the R-806 pair.
- **Evidence:**
  - `tests/TupleIndexBoundWalk.fss`.
  - `tests/TupleIndexExclusionWalk.fss` with its `.test`.
  - The distance stage.
  - The specification's Appendix I, `revival-index`.
  - Detail: `rung-index-bound/REPORT.md` sections 1, 5 and 6.
- **Could not resolve:**
  - "so a program's own `Index` is not it" next to "Walk refuses a program's own top-level type named `Index`": unclear wording. If walk refuses such a type, the first sentence can only apply to the compiled path or to a type that is not top-level. The entry does not say which.
  - R-805: unclear wording. Tuples of `Index` types are `Index`, so the entry does not make clear whether the checker's refusal of a tuple expression is a defect or a rule.

## F-119

- **Established:** The library's scalar extension is eight generic declarations: `+`, `-`, `MIN` and `MAX` between an `Array[\T,I\]` and a scalar `T`, in both orders. The bounds are:
  - `+` and `-`: `T` extends `Number` and `AdditiveGroup[\T\]`;
  - `MIN`: `T` extends `Number` and `StandardMin[\T\]`;
  - `MAX`: `T` extends `Number` and `StandardMax[\T\]`;
  - `I` extends `Index` in all eight.

  Walk checks a program's overloads against these only on a cold cache (F-269). So a passing run of `ArrayOperatorsBesideLibrary` proves the program's overloads coexist with the library only if the run started from an empty cache.
- **Conditions:** The coexistence claim holds only for cold-cache runs.
- **Consequence:** Run that test with an empty cache (for example `COLD_CACHE=1`) before concluding anything about coexistence.
- **Evidence:**
  - `tests/ArrayScalarExtension.fss` and `tests/ArrayOperatorsBesideLibrary.fss`, with the fixture `test_library/ArrayOperatorVocabulary`.
  - The bounds read in `FortressLibrary.fsi`.
  - Detail: `reviews/library-scalar-extension-review.md`, change 1.
- **Could not resolve:** nothing.

## F-133

- **Established:**
  - The one library's scalar ranges (plain, strided and mapped) are over `ZZ32` only (P-77).
  - Under walk, a range that reaches `ZZ32`'s minimum or maximum has the right size and elements. A strided range whose bound difference leaves `ZZ32` raises `IntegerOverflow` at construction (R-522).
  - `a:b:c` is typed `Range[\ZZ32\]`, which is not a generator, so the compiled checker refuses `seq(a:b:c)` (R-661). That is why `SUFFIX_SUM` loops over `seq((0 # (|x| - 1)).reverse)`.
  - The full sequential ranges' `map` returns a `SimpleMappedSeqIndexed`, whose `reverse` is a `SimpleMappedIndexed` over the reversed range. `seq(0:6:2).map(fn x => x + 1).reverse.asString` prints `mapped(7,5,3,1)`.
  - On the compiled path, the compiler's library has no strided range (R-514), and its range `IN` and `=` are always `false` (R-479, R-481).
  - When the compiled checker reads the one library, a `case` without a comparison operator, whose guard's type is a type variable bounded by a `Contains` type or a union of them, never matches. It compares by `=` where the specification uses ∈ (R-480). Over the compiler's library the checker picks ∈.
- **Conditions:**
  - The overflow and the mapped reverse hold under walk.
  - `seq(a:b:c)` is refused by the compiled checker.
  - The `case` defect holds for the compiled checker over the one library.
- **Consequence:**
  - Use `ZZ32` ranges.
  - Avoid strided ranges near `ZZ32`'s limits.
  - Use R-661's workaround in place of `seq(a:b:c)` on the compiled path.
  - Do not rely on a comparison-less `case` over a `Contains`-bounded variable when compiling against the one library.
- **Evidence:**
  - `tests/RangeZZ32RungJ.fss`, `tests/RangeBoundsRungO.fss`, `tests/SeqRangeTopRungO.fss`, `tests/RangeEmptyHashRungO.fss`, `tests/RangeDeclarations.fss` and `tests/IntegerOrderNumerals.fss`.
  - Detail: three reports.
- **Could not resolve:**
  - "The full sequential ranges": a library concept I lack (range kinds, as in F-89). I cannot tell whether "full" is a kind and "sequential" means wrapped in `seq`.
  - The example `seq(0:6:2)...`: unclear wording. It uses the `seq(a:b:c)` form that the previous sentence says the compiled checker refuses. I infer that it holds under walk only, but the entry does not say so.
  - "a `case` with no comparison operator, whose guard is typed by a type variable bounded by a `Contains` type": a language concept I lack (`Contains` types, and which part of a `case` the "guard" is). Not in the skill.

## F-230

- **Established:** `IntMap`'s `UPLUS` throws `KeyOverlap` whenever the two maps share a key, in either operand order and even when the values are equal. So every `IntMap` comprehension or map expression with a repeated key throws, because `fromCC` builds them by `UPLUS`. `Map`'s comprehension does the same. The specification calls only a different value an error. The team's comments on `IntMap.UPLUS` state that it throws on any shared key, so the entry calls the same-value case "a limit, not a departure".
- **Conditions:** `IntMap`, and also `Map`'s comprehension. The same-value case is observed, not tested.
- **Consequence:** Do not write repeated keys in `IntMap` or `Map` comprehensions, even with equal values.
- **Evidence:**
  - `tests/IntMapUplusSingleton`, `IntMapUplusManyEntry` and `IntMapComprehensionRepeatedKey`, which assert different values.
  - The same-value case was seen in a probe only.
  - `Library/IntMap.fss` and `Library/Map.fss`.
  - `basic/expressions/comprehensions.tex`.
  - Detail: `rung-library-factories/REPORT.md` sections 1 and 6.
- **Could not resolve:**
  - "a limit, not a departure": unclear wording, and record terms not defined in the skill. I cannot tell whether the same-value throw counts as a defect to fix, or as accepted behaviour that a worker should leave alone.
  - "`fromCC`": a library name I do not know. Not needed to act.

## F-249

- **Established:**
  - Under walk, the top-level `opr ||(a:String, b:String)` reaches the string objects' own `||` through its `typecase`. The string objects' own `||` are those of `FlatString` and `EmptyString`, and those that `Concatenable` declares for `CatString` and `SubString`.
  - `FortressLibrary` sees these operators only where an api it imports states them. `FlatString`'s api does, and `String.fsi` states `Concatenable`'s and `EmptyString`'s.
  - So `"ab" || t`, with `t: String = "cd"`, is a flat `FlatString` (depth 0).
  - Two literals concatenated are folded into one before walk runs (F-343).
- **Conditions:** Under walk, for a program that imports no api.
- **Consequence:** Concatenating a `FlatString` and a `String` gives a flat result. A new string object's `||` must be stated in an api that `FortressLibrary` imports.
- **Evidence:** `tests/StringConcatenationFamiliesWalk.fss`. Detail: `rung-symbolic-library/REPORT.md` section 12, and `perf-probes/symbolic-operators/REPORT.md` sections 2.2 and 2.4.
- **Could not resolve:**
  - "This holds for a program that imports no api": unclear wording. It does not say what changes when the program imports an api: which api, and why the program's imports would affect the library's dispatch.
  - "three each": unclear wording. I cannot tell what the three are, perhaps three overloads of `||` each.
  - "depth 0": a library concept I lack. I take it as the nesting depth of a `CatString` tree.

## F-152

- **Established:**
  - `Vector` and `Matrix` are the only array traits with an algebra, `AdditiveGroup`. Their element must be a `Number`.
  - They get `+`, `-`, unary `-` and `zero`, and nothing else: they extend `AdditiveGroup` and exclude `AnyMultiplicativeRing`.
  - `Array3` has no algebra (R-292).
  - `×` applies to no array, by design. Juxtaposition is the inner product, and the elementwise product is `pmul` (R-293).
  - Walk accepts, without checking, a type that extends both `Matrix` and `MultiplicativeRing`, and its `+` then fails (R-371).
  - The specification's `T^n` denotes these traits, but neither path accepts it (R-24).
- **Conditions:** `Vector` and `Matrix` only.
- **Consequence:**
  - Use juxtaposition for products and `pmul` for elementwise products.
  - Do not make an array type a `MultiplicativeRing`.
  - Do not write `T^n`.
- **Evidence:** Read in `FortressLibrary.fsi`. Detail: `run-c4/probes/vocabulary/REPORT.md`, and `reviews/array-design-ways.md` section 2. No test is named.
- **Could not resolve:**
  - "carrier": an algebra term. I read it as a type that implements the algebra. Clear enough.
  - "by design" next to a ledger row (R-293, "the excluded ring"): unclear wording. It does not say whether R-293 records a gap or the reason for the design.

## F-154

- **Established:**
  - Matrix and vector products share `nat` size parameters between their parameter types, for example `m` in `Matrix[\T,n,m\]` times `Matrix[\T,m,p\]`, and in `DOT`.
  - Each product name is overloaded. So under walk, a product with mismatched shapes matches no overload and stops the run at dispatch, with an error no `catch` can take (R-254 gives a catchable workaround).
  - A declaration that is not overloaded fails instead with a unification error that names the size, as the APL model's `pick` does. No library product is like that.
- **Conditions:** Under walk.
- **Consequence:** A shape mismatch in a library product kills the run. Check shapes before the call, or use R-254's workaround.
- **Evidence:** Observed under walk for a mismatched `DOT`, and in a probe where a `try` caught nothing. No test or command is given. Detail: `apl/mg/NOTES-swap.md`.
- **Could not resolve:**
  - "where a `try` around a mismatched call caught nothing": unclear wording. It does not say whether this refers to the unification error of the non-overloaded declarations, or to the dispatch error as well.
  - The entry names no test, and no command with its output, as evidence.

## F-156

- **Established:**
  - The interpreter's library has no reshape, plane, gather, outer product or ravel over arrays. A plane takes one plane of a rank-3 array as a matrix.
  - The specification names none of these, so their absence is a limit, not a defect.
  - Run C4's vocabulary (`FlatArrays.fsi`) declares `view`, `heads`, `plane`, `gather`, `onehot` and `flat` itself.
  - By `library.md`, these operations belong in the library.
- **Conditions:** Today's library.
- **Consequence:** The library is the right home for these operations. Moving them out of the model program needs a brief (`library.md`).
- **Evidence:** A search of `Library/*.fsi`. Detail: `run-c4/probes/vocabulary/REPORT.md`.
- **Could not resolve:**
  - "a limit, not a defect": unclear wording, as in F-230. If it is not a defect, I cannot tell whether a worker who meets the gap should record a ledger row or just add the operation.
  - "Run C4": I take it as the flat program (the skill calls it C4).

## F-157

- **Established:**
  - In the library, an array is a trait with `get` and `put`, and a view is an object that implements that trait over other storage. `TransposedMatrix` is an example.
  - Under walk, a subtype of `Matrix` that overrides `mul` gets its product through the library's juxtaposition and `DOT`, which forward to `mul`, with no api line needed.
  - Two measurements under walk at `b176a4b79` showed library views are slower:
    - the row slice `m[i,:]` took 5 times as long as a six-line user view (R-298);
    - a diagonal as a plain `Matrix` view, without the override, took 13 times as long as a row-scaling operator at n = 16, and 58 to 63 times at n = 64 (R-299).
- **Conditions:** Under walk only. Measured at `b176a4b79`.
- **Consequence:** For speed, write your own view, or override `mul` in the view. The override's effect on the compiled path is unknown.
- **Evidence:** Measurements only, no test. Detail: `reviews/c4-flatarrays-review.md` section 1, and `run-c4/probes/vocabulary/diag-override.md`.
- **Could not resolve:**
  - "(R-299, which says 54)": unclear wording. The ledger row gives 54 times, but this entry gives 58 to 63. It does not say which figure is right, or whether the row should be corrected.

## F-158

- **Established:**
  - `fill` takes a value, and `tabulate` takes a function. Both are defined where the array "diamond" meets, in `StandardMutableArrayType` and `ImmutableArray1` (P-89).
  - `Vector` and `Matrix` redeclare them at their own type, with the meet's bodies.
  - `copy` is also declared on the meet. If it were declared only in each leaf, the Meet Rule would refuse the meet.
  - The function-taking factories are `tabulatedArray1` to `tabulatedArray3` and `tabulatedVector`.
- **Conditions:** The array traits.
- **Consequence:** Declare a method that both sides of the diamond need on the meet traits, not only in the leaves.
- **Evidence:** `tests/TabulateRungA.fss`. Detail: `rung-tabulate/REPORT.md` section 2.
- **Could not resolve:**
  - "the array diamond", "the traits below both sides of the diamond" and "leaf": a library concept I lack, not in the skill. I cannot tell which traits form the diamond's top and sides. A diamond has one bottom, yet two traits are named as "below both sides". So "leaf" versus "meet" is unclear to me.

## F-229

- **Established:**
  - `array1` and `array2` choose a vector or a matrix by a `typecase` over a "witness" of their result type: `__thrower[\X\]`, a `() -> X` function that is never called.
  - Only the eight number types get a vector or matrix. Each branch builds the array at that type and returns it through `cast`. Any other element type gets a plain array.
  - The arrays are invariant, so a branch matches only its exact type.
  - `Number` and `AnyIntegral` get a plain array, because `Vector[\Number,n\]` is not well-formed under the element bound. The specification would make it a vector. That case is contested (R-729).
  - Under walk, a type parameter inferred from a `ZZ32`, `ZZ64` or `RR64` value is that type, so it gets a vector.
  - The witness is of the result type because a witness of the element type failed while `ZZ32` values were native `Int` objects (now gone).
  - Probes showed the shape on both paths:
    - Walk ran the uncast `typecase`. The checker accepted it only with `cast`.
    - The checker accepted a plain `RR64` factory beside the generic one; walk refused that pair at load.
    - Walk's present load check (F-27) was not run on the pair. By reading the code, it would refuse the pair by the Return Type Rule.
  - The shape bears on array decision A, how an array of a number type gets its unboxed store (P-85).
- **Conditions:** The eight number types. The probes ran outside the library and are not gated.
- **Consequence:**
  - Expect a plain array for `Number`, `AnyIntegral` or a non-number element type.
  - Use the witness-plus-`cast` shape for type-directed choice that both paths accept.
  - Do not add a plain factory beside the generic one.
- **Evidence:**
  - Under walk, `tests/ArrayFactoryNumberTypes`, `ArrayFactoryAbstractNumber` and `tests/ArrayInferredElementVectorWalk`.
  - The probes are in history before `84aef6a4f`.
  - Detail: `rung-library-factories/REPORT.md` sections 1, 3 and 4, and `reviews/array-design-ways.md` sections 0 and 3.
- **Could not resolve:**
  - "`Vector[\Number,n\]` is not well-formed under the element bound": unclear wording. F-152 states the bound as "their element must be a `Number`", and `Number` would seem to meet that. The bound must be stronger, perhaps self-typed, but no entry here states it.
  - "a type parameter inferred from a `ZZ32`, `ZZ64` or `RR64` value": unclear wording. It does not say what happens for the other five number types, which the factories also cover.
  - "in `additiveIdentity`'s shape": a library pattern I lack, not in the skill.
  - "array decision A": unclear wording. P-85 is cited, but I cannot tell whether "A" is a label inside P-85.

## F-264

- **Established:**
  - In the interpreter's library, these get their declared type through `cast[\T\](x)`, which returns `x` if it has type `T` and raises `CastError` otherwise:
    - ten operators: `Vector`'s and `Matrix`'s `+`, binary and unary `-`, `scale` and `pmul`;
    - three factory branches for lowest index 0: `__builtinFactory1`, `__immutableFactory1` and `__builtinFactory2`;
    - the sub-arrays that `a[:, j]` and `a[i, :]` pass to `Col` and `Row`.
  - The operators build their result through the inherited `map`/`ivmap`, and so through `replica`. The subscripts build an unsized `Array` that is cast to the sized `Array2`.
  - Five bodies need no cast because they build with `fill` or `tabulate`: `vector(v)`, `tabulatedVector`, `matrix(v)`, `rmul` and `lmul`.
  - The compiled checker accepts all these bodies.
  - A `Vector` whose `replica` returns a non-`Vector`, or a `Matrix` whose `replica` returns a non-`Matrix`, raises `CastError` at the ten operators.
- **Conditions:** The casts hold under walk at the eight number types.
- **Consequence:** A user subtype of `Vector` or `Matrix` must make `replica` return the same family, or the operators fail at run time.
- **Evidence:**
  - The distance stage.
  - `tests/VectorMatrixCastsWalk.fss`.
  - Detail: `rung-array-sites/REPORT.md` sections 1 and 5, and its `SKEPTIC.md` section 3.
- **Could not resolve:**
  - The entry gives no test for the `CastError` case. It cites only `SKEPTIC.md`. Otherwise clear.

## F-279

- **Established:**
  - Under walk, an `Array2` or `Array3` whose lowest index is above zero slices like a 0-based one, and so does a shifted `Array2`.
  - `subarray` passes the offset minus the base to its 0-based views, and `Array3`'s `[:]` passes its base, as `Array1`'s do. `SubArray2.subarray` subtracts its own base.
  - So these read the right elements: a slice of a shifted `Array2`, and the `shift` of a slice, of a column, of a row or of a shifted `Array2`.
  - Compiled under the one library, a column or row subscript of a shifted `Array2` is refused, because `shift` returns an unsized `Array` (R-1161).
- **Conditions:** The slicing holds under walk. The refusal holds on the compiled path with the one library.
- **Consequence:** Slicing at a nonzero base can be trusted under walk. On the compiled path, do not take a column or row of a shifted `Array2`.
- **Evidence:** `Array2SliceAtNonzeroBase`, `Array3SliceAtNonzeroBase` and `Array2ShiftedSlice`. Detail: two reports.
- **Could not resolve:** nothing that blocks. The tests are named without a folder or suffix. I assume `tests/*.fss`.

## F-284

- **Established:** Under walk, `Generator22D`'s `rects` yields every contiguous rectangle of an `Array2` exactly once. `rectsImpl` uses `DIV`, because `/` on integers gives a rational. The compiled prelude has no `Generator22D`.
- **Conditions:** Under walk. Not available on the compiled path with the prelude.
- **Consequence:** Use `DIV` for integer division in library code. `rects` is walk-only until the switch-over.
- **Evidence:** `tests/Generator22DRects.fss`. `opr-overview.tex` gives the `/` rule. Detail: `rung-team-demos/REPORT.md` section 2.
- **Could not resolve:** nothing.

## F-317

- **Established:** The comment on the scalar-extension block in `FortressLibrary.fsi` was written by the revival (`c2b4e2c95`, `581356f32`), not by the team. It says that a static checker loses a sized argument's rank and size in the block's result. The team's own statement on per-type array storage is the message of commit `353818213` (Maessen, 2008-07-28, "Immutable arrays of unboxed RR64").
- **Conditions:** It concerns that comment only.
- **Consequence:** Do not cite that comment as the team's intent. For the team's intent on per-type storage, cite `353818213`.
- **Evidence:** `git blame` and `git show`. Detail: `reviews/array-design-ways.md` section 9.
- **Could not resolve:** nothing.

## F-170

- **Established:** In the specification, ranges are over ℤ32. A numeral or a `nat`/`int` static parameter used as an operand of an explicit range (such as `a#n`) converts to ℤ32, and an operand of any other integer type is a static error. A loop that needs a wider counter runs over a ℤ32 range and widens each element. The specification's two examples that built `ZZ64` ranges (`Expr.Do.mySum`, `Generators.GeneratorDefn`) are rewritten over ℤ32, and `ant testSpecData` runs both.
- **Conditions:** Explicit ranges.
- **Consequence:** Write ranges over `ZZ32`, and widen inside the loop.
- **Evidence:**
  - `Specification/basic/expressions/ranges.tex`, "Ranges".
  - `ant testSpecData` (F-114).
  - Detail: `rung-spec-ranges/decision-record.md` sections 2 and 3.
- **Could not resolve:** "explicit range": I take it as one written with `#` or `:`, as opposed to an implicit subscript range such as `[:b]`. Clear enough.
