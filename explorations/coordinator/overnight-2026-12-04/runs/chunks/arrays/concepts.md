<!-- The terms that the chunk "arrays" uses without defining them, for the skill, and the skill sentences that the chunk finds false, 2026-12-04. -->

# Concepts for the chunk "arrays"

Each term, the entries that use it, and where it should be defined for every worker.

- **walk**, **the compiled path**, **both paths**: the interpreter, the bytecode compiler, and the two together. All entries. The `fortress-repo` core.
- **the interpreter's library**, **the one library**, **the compiler library** (or **the compiler's prelude**, `CompilerLibrary`): the library under `Library/`, the same library as the compiled path's future one, and the compiled path's present library. F-81 to F-93, F-133, F-276, F-278, F-284. The `fortress-repo` core.
- **the compiled checker**: the Scala static checker. Most entries. The `fortress-repo` core.
- **the distance**, **the distance stage**: the count of the compiled checker's errors over the library's components, and the gate stage that measures it. F-81, F-90, F-264, F-276, F-278. The `fortress-repo` core (gate).
- **switch-over**: the step at which the compiled path takes the interpreter's library. F-90 (P-54's later change, in the rows). The short orientation.
- **Meet Rule**, **meet**: the overloading rule that two overlapping declarations need one on their intersection, and that declaration. F-81, F-82, F-91, F-158. An area part (the library or overloading).
- **result-only type parameter**: a type parameter that occurs only in the result type. F-84. An area part (inference).
- **witness**, **witness `typecase`**: `__thrower[\X\]`, a `() -> X` never called, and a `typecase` on it. F-229 defines it; F-57 and F-59 (other chunks) use it. An area part (the library), since three entries use it.
- **`Contains`**: the library's trait of a membership `IN`, which ranges extend. F-133. An area part (the library).
- **array decision A**: the open question how an array of a number type gets its unboxed store. F-229, F-317. The short orientation, or the array area part when the design returns.
- **a worker's choice; a review's ruling**: a choice that a worker, or a review at a default, landed without the curator's word; it holds until the curator decides otherwise, and another worker may change it under `exploring.md`, "The choices that are yours". F-84, F-92, F-93. The `fortress-repo` core, "The record".
- **limit, departure, defect**: a behaviour that neither the specification nor the team's design asks to change (no row); a difference from the specification or the team's library; and a case that they ask for and the tree lacks (a row). F-156, F-230. The `fortress-repo` core, "The record".
- **the range kinds**: left, right, full, compact and bounded ranges, full sequential ranges, and their comparisons `CMP` and `FORWARD_CMP`; `narrowToRange`. F-89, F-91, F-133, F-279. The library area part (`library.md`).
- **`Indexed`'s three subscripts; `CAP`**: the subscripts by an index, by a range and the third; `CAP`, the spelled name of ∩, as `SQCAP` of ⊓. F-82. `library.md` for the subscripts; the core's "Fortress as a language" for spelled operator names.
- **the array trait diamond**: `Array` and `StandardImmutableArrayType` both declare `fill` and `copy`; `StandardMutableArrayType` is where they meet; the leaves are `ImmutableArray1`, `Array1`, `Array2` and `Array3`. F-158. `library.md`.
- **a string's depth**: the nesting of its `CatString` tree. F-249. `library.md`.
- **store**: the object that holds an array's elements. Defined in F-229, which with P-85 alone uses it.
- **`QQ`'s +∞, −∞ and 0/0**: for F-131's chunk (integers), the short orientation's numbers.
- **rank**: a range's or an array's number of dimensions. F-82, F-89, F-91, F-156. Plain enough; no definition needed beyond F-82's clause.

### Added by the judge, from the second cold read

Terms that the second reader still lacked in the final text. Each belongs to the skill, not to one entry.

- **rung; the rung's report, review or skeptic**: one unit of work of the compile ladder, with its folder `explorations/compile-ladder/rung-*/`, its `REPORT.md` and, where it had one, its skeptic's review (`SKEPTIC.md` or a section of the report). F-83, F-89, F-92, F-93, F-229, F-230, F-264, the new `MatchFailure` entry. The short orientation.
- **the prefix `#` range forms**: `#n`, `#(0,n)`, `a#n`, a range given by its lower bound and its count. F-89, F-133, F-170. The core's "Fortress as a language".
- **`LEXICO` and the comparison values**: `LessThan`, `EqualTo`, `GreaterThan` and `Unordered`, and their lexicographic combination by `LEXICO`, as `Specification/advanced-lib/comparison.tex` tables it. F-92. `library.md`.
- **the compact kinds; `BoundedRange`**: the range kinds' names as the library's `RangeInternals` declares them; with the range kinds above. F-89. `library.md`.
- **`UPLUS`**: the spelled name of ⊎, a disjoint union, here of two maps. F-230. The core's "Fortress as a language", with the other spelled operator names.
- **`replica`, `shift`, `Col` and `Row`**: an array's method that makes an array of the same layout (F-264 says it), the method that gives the array at a new origin, its lowest indices (`shift(newOrigin)`), and the column and row objects of `Array2`'s subscripts. F-264, F-279. `library.md`.
- **carrier**: a type that extends an algebraic trait at its own type, as a ring does. F-152. `library.md`, with the algebra of the arrays.
- **String's api and the trait `String`**: the api `Library/String.fsi` of the component `String.fss`, apart from the trait `String`, which `FortressLibrary` declares. F-83, F-249. `library.md`.

## For the skill writer

- `.claude/skills/fortress-repo/references/sources.md:654`: "`revival-changes.md`, "`UPLUS` of `IntMap`s on a shared key"". `revival-changes.md` holds no such section; no line of it names `IntMap` or `KeyOverlap`. The property is F-230's.
