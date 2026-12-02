<!-- The claims of the 7 FACTS entries of the section "The library's arrays and algebra" that the sorting map's refresh of 2026-12-02 read again (changed or added since 2026-11-24, F-175, and the seven that the map kept whole across subjects), each with its kind, its role, its subject and its fate, in the form of the claims files of 2026-11-24 (`brief-claims.md`) with the body characterization taken in; written at base 274357bd3, judging each claim by the re-sort's rules of 2026-12-01. -->

# Claims refreshed: the section "The library's arrays and algebra"

Conventions. Each claim is `cN · kind · role · subject · sentence → fate`. The kind is the claims files' (property, defect, history, plan, choice, detail, tests, pointer), the claim's kind at the base; where it was another on 2026-11-24, both are given. The role is the job the sentence does for its entry, one of the experiment's six parts of an entry body: claim, condition, mechanism, requirement (what the claim means for the work), evidence or history; a role other than claim names the claim it serves ("of c1"). The fate: stays; moves to F-n (a head claim with the claims that serve it, or a merge); is copied to F-n as well; is cut (the reader does not need it; the history keeps it); or is gone at the base. A defect keeps its bare verdict with its row's number, and its description goes to the row ("R-n"). A claim kept word for word from 2026-11-24 keeps its number and its sentence; a claim new at the base takes the next number. "Overlap" gives the search for each new claim; for the claims kept from 2026-11-24 the overlap of the claims file of that day stands. Ledger rows are cited `R-N`.

## F-151, "In the interpreter's library, `Vector`, `Matrix` and their factories and operators bound ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-arrays.md): F-151 · split: keeps "the library: the array element bound and algebra" (owner) · parts: "the library: array factories and the witness typecase" (8) to F-229 · out: history 12; plan 5.
- Now: F-151 · stays as it is: "the library: the array element bound and algebra" (owner) · refreshed (was split).
- Claims:
  - c1 · property · claim · the library: the array element bound and algebra · `Vector`, `Matrix`, their factories and operators bound their element by `T extends { Number, MultiplicativeRing[\T\] }`. → stays
  - c2 · property · mechanism of c1 · the library: the array element bound and algebra · `Number` declares no arithmetic, so the checker accepts the bodies' arithmetic only through `MultiplicativeRing[\T\]`. → stays
  - c3 · property · condition of c1 · the library: the array element bound and algebra · `Number` stays in the bound though it has no `comprises` clause now (F-324). → stays
  - c4 · property · condition of c1 · the library: the array element bound and algebra · The four juxtapositions of a vector or matrix with a scalar stand beside those with a `String`, and the checker finds no error in them (F-53). → stays
  - c5 · plan · evidence of c4 · the library: the array element bound and algebra · No run measures what now keeps a scalar `T` apart from `String`. → stays
  - c6 · property · condition of c1 · the library: the array element bound and algebra · The vector norm is declared at each of the eight number types, and converts by its element type's getter `asRR64`, save at `RR64` (F-324). → stays
  - c7 · property · condition of c1 · the library: the array element bound and algebra · The eight number types meet the bound; `Number` and the numeral types do not, so `Vector[\Number,n\]` is not well-formed. → stays
  - c8 · property · requirement of c7 · the library: the array element bound and algebra · `array1` and `array2` have no branch for `Number` and give a plain array there (F-229). → stays
  - c9 · property · condition of c1 · the library: the array element bound and algebra · The checker accepts a call whose argument's type is built from the caller's own type parameter under the same bound, such as `squaredNorm(me)` (F-227). → stays
  - c10 · pointer · condition of c1 · the library: the array element bound and algebra · The scalar extension has bounds of its own (F-119). → stays
  - c11 · tests · evidence of c1 · the library: the array element bound and algebra · `tests/ArrayElementAlgebra.fss`, under walk. → stays
  - c12 · history · claim · the library: the array element bound and algebra · The bound is the default that `reviews/array-fork2-judgement.md` recommended. → stays
  - c13 · pointer · evidence of c1 · the library: the array element bound and algebra · Detail in that judgement, sections 2.5, 2.9, way 3 and 4. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-arrays.md`, F-151; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: `Vector`, `Matrix`, their factories and operators bound their element type by `T extends { Number, MultiplicativeRing[\T\] }` (c1); the body serves it.
- Note: c8 (`Number` gets no branch in `array1` and `array2`) is the consequence of c7 that a worker meets, so it stays and no longer moves to F-229. c5 says what no run measured, the limit of c4's evidence. c12 marks the bound as a recommended default, not the curator's decision, so it stays as a choice.

## F-152, "`Vector` and `Matrix` are the only array traits with an algebra, `AdditiveGroup`, and ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-arrays.md): F-152 · rewritten in place: "the library: the array element bound and algebra" (owner F-151) · defects: R-292 (3); R-371 (5); R-24 (6).
- Now: F-152 · stays as it is: "the library: the array element bound and algebra" (owner F-151) · defects: R-292 (3); R-371 (5); R-24 (6) · refreshed (was rewritten).
- Claims:
  - c1 · property · claim · the library: the array element bound and algebra · `Vector` and `Matrix` are the only array traits with an algebra, `AdditiveGroup`, and their element must be a `Number`. → stays
  - c2 · property · condition of c1 · the library: the array element bound and algebra · They inherit `+`, `-`, unary `-` and `zero`, and nothing from another algebraic trait. → stays
  - c3 · defect · condition of c1 · the library: the array element bound and algebra · `Array3` has no algebra (R-292). → stays; description to R-292
  - c4 · property · condition of c1 · the library: the array element bound and algebra · `×` reaches no array, by design: juxtaposition is the inner product (R-293); the elementwise product is `pmul`, on `Vector` and `Matrix`. → stays
  - c5 · defect · requirement of c1 · the library: the array element bound and algebra · Walk accepts unchecked a carrier that extends both `Matrix` and `MultiplicativeRing`, and its `+` then fails (R-371). → stays; description to R-371
  - c6 · defect · condition of c1 · the library: the array element bound and algebra · The specification's `T^n` denotes these traits (R-24), and neither path takes it. → stays; description to R-24
  - c7 · pointer · evidence of c1 · the library: the array element bound and algebra · Detail in `reviews/array-design-ways.md`, section 2. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-arrays.md`, F-152; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: `Vector` and `Matrix` are the only array traits with an algebra, and their element is a `Number` (c1); the body serves it.

## F-264, "In the interpreter's library, ten `Vector` and `Matrix` operators and three branches of ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-arrays.md): F-264 · split: keeps "the library: array casts" (owner) · parts: "the library: fill and tabulate" (6) to F-158 · out: history 10; detail 3 · cut: copied gate value (7).
- Now: F-264 · rewritten in place: "the library: array casts" (owner) · cut: history 10 · refreshed (was split).
- Claims:
  - c1 · property · claim · the library: array casts · Ten `Vector` and `Matrix` operators, three factory branches and the `Array2` column and row subscripts get their declared type through `cast`. → stays
  - c2 · property · mechanism of c1 · the library: array casts · `cast[\T\](x)` returns `x` if it has type `T`, and raises `CastError` if not. → stays
  - c3 · detail · condition of c1 · the library: array casts · The nine operators, the three factory branches and the two subscripts, by name. → stays
  - c4 · property · mechanism of c1 · the library: array casts · Each operator builds its result with the inherited `map` or `ivmap`, typed `Array1` or `Array2`, through `replica`. → stays
  - c5 · property · mechanism of c1 · the library: array casts · Each subscript builds its sub-array with a range subscript, which answers an unsized `Array`. → stays
  - c6 · property · condition of c1 · the library: array casts · Five bodies build with `fill` or `tabulate` and need no cast (F-158). → stays
  - c7 · property · evidence of c1 · the library: array casts · So the compiled checker accepts all these bodies. → stays
  - c8 · property · claim · the library: array casts · Under walk each cast holds at the eight number types. → stays
  - c9 · property · requirement of c1 · the library: array casts · A `Vector` or `Matrix` whose `replica` answers another kind raises `CastError` at the ten operators. → stays
  - c10 · history · evidence of c8 · the library: array casts · When the casts landed, no walk value moved in 42 test files and four demos, and the suite and microGPT's quick pair passed. → cut
  - c11 · tests · evidence of c8 · the library: array casts · `tests/VectorMatrixCastsWalk.fss`. → stays
  - c12 · pointer · evidence of c1 · the library: array casts · Detail in `rung-array-sites/REPORT.md` and `SKEPTIC.md`. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-arrays.md`, F-264; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: ten operators, three factory branches and two subscripts get their declared type through `cast` (c1); the body serves it.
- Note: c6 (which bodies need no cast) limits c1 and stays, no longer moving to F-158; c7 is the claim's gate, the distance stage, not a copied value; c10, the comparison made when the casts landed, is cut, since c8 has its test.

## F-279, "Under walk an `Array2` or `Array3` based above zero slices like a 0-based one, and so ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-arrays.md): F-279 · rewritten in place: "the library: array views and slices" (owner F-157) · out: detail 2 · defects: R-808 (3, 4).
- Now: F-279 · rewritten in place: "the library: array views and slices" (owner F-157) · cut: detail 2 · defects: R-1161 (7) · refreshed.
- Claims:
  - c1 · property · claim · the library: array views and slices · `Array2.subarray` and `Array3.subarray` hand their 0-based views the offset less the base, and `Array3`'s `[:]` passes its base, as `Array1`'s do. → stays
  - c2 · detail · evidence of c1 · the library: array views and slices · `FortressLibrary.fss:2999`, `:3401`, `:3380`, `:2711`, `:3083`. → cut
  - c3 · property (on 2026-11-24 defect) · claim · the library: array views and slices · `SubArray2`'s own `subarray` subtracts its own base, so a slice of a shifted `Array2` reads the right elements. → stays
  - c4 · property (on 2026-11-24 defect) · claim · the library: array views and slices · So does the `shift` of a slice, of a column, of a row or of a shifted `Array2`. → stays
  - c5 · tests · evidence of c1, c3, c4 · the library: array views and slices · Tests: `Array2SliceAtNonzeroBase`, `Array3SliceAtNonzeroBase`, `Array2ShiftedSlice`. → stays
  - c6 · pointer · evidence of c1 · the library: array views and slices · Detail in the `rung-slices-list-equality` and `rung-library-arrays-strings` reports. → stays
  - c7 · defect · condition of c4 · the library: array views and slices · Compiled under the one library, a column or row subscript of a shifted `Array2` is refused, since `shift` answers the unsized `Array` (R-1161). → stays; description to R-1161
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-arrays.md`, F-279; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: under walk an `Array2` or `Array3` based above zero, and a shifted `Array2`, slice like a 0-based one (c1, c3); the body serves it.
- Note: c3 and c4 are properties at the base (R-808 fixed). c2 holds only line numbers and is cut.

## F-368, "Under walk a top-level array literal with a declared type is built into the library array ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-arrays.md): F-368 · rewritten in place: "walk: array literals" (owner) · out: detail 3 · defects: no row named (5); R-1022 (6); R-49 (8); R-1024, R-1025 (9).
- Now: F-368 · stays as it is: "walk: array literals" (owner) · defects: no row named (5); R-49 (8); R-1025 (9) · refreshed (was rewritten).
- Claims:
  - c1 · property · claim · walk: array literals · Under walk a top-level array literal with a declared type is built into the library array of that type, in the variable's cell. → stays
  - c2 · property · mechanism of c1 · walk: array literals · An immutable variable's literal is built when the cell is first forced, so a reader above, an importer and the type check see the array; a `var`'s is built by `forVarDecl4`. → stays
  - c3 · detail · mechanism of c1 · walk: array literals · `LazilyEvaluatedCell.getValueNull`, `BuildEnvironments.forVarDecl4`, `LHSEvaluator.topLevelArray`, `libraryArray`. → stays
  - c4 · property · requirement of c1 · walk: array literals · So a model table can be a top-level literal with a declared type, as `shp: ZZ32[9] = [...]`. → stays
  - c5 · defect · condition of c4 · walk: array literals · The code generator compiles no array literal, so such a line does not compile. → stays
  - c6 · property (on 2026-11-24 defect) · condition of c1 · walk: array literals · The declared size is checked at the top level by `forVarDecl4` and in a block by `LHSEvaluator.forLValue`, with one message. → stays
  - c7 · property · condition of c1 · walk: array literals · A field declaration of an object takes the same code. → stays
  - c8 · defect · condition of c1 · walk: array literals · An untyped top-level literal stays a paste (R-49). → stays; description to R-49
  - c9 · defect · condition of c1 · walk: array literals · A `var` bound in a block to a literal is mutable, and a literal assigned to a variable is not built (R-1025). → stays; description to R-1025
  - c10 · tests · evidence of c1, c6, c9 · walk: array literals · Six tests, from `ObjectFieldArrayLiteral` to `ArrayLiteralLocalVar`. → stays
  - c11 · pointer · evidence of c1 · walk: array literals · Detail in `rung-toplevel-array-literal/REPORT.md`. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-arrays.md`, F-368; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: under walk a top-level array literal with a declared type is built into the library array, in the variable's cell (c1); the body serves it.
- Note: c6 and c9's first half are properties at the base (R-1022 and R-1024 fixed). c3 names the route a worker needs. c5 points to the skill's list of what the code generator refuses, as the condition of c4.

## F-379, "The one library and walk declare `ZZ32`, `ZZ64`, `ZZ`, `NN64` and `RR64` each as one ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-arrays.md): F-379 · split: keeps "the library: the number types as value objects" (owner) · parts: "walk: the load check of a generic beside a plain declaration" (6-8) to F-252 · out: detail 3 · defects: R-697, R-1044 (8).
- Now: F-379 · split: keeps "the library: the number types as value objects" (owner) · parts: "walk: the load check of a generic beside a plain declaration" (7 with 8) to F-252, copying 12 · defects: R-959 (4); R-550 (7); R-697, R-1044 (8) · refreshed.
- Claims:
  - c1 · property · claim · the library: the number types as value objects · The one library declares `ZZ32`, `ZZ64`, `ZZ`, `NN64` and `RR64` each as one value object. → stays
  - c2 · property · mechanism of c1 · the library: the number types as value objects · Walk builds their native values from the glue classes of the same names, found by a table. → stays
  - c3 · detail · mechanism of c2 · the library: the number types as value objects · `FortressLibrary.fss:384`, `:846`, `:951`, `:1063`, `:1170`; `BuildEnvironments.java:459-470`. → stays
  - c4 · property · condition of c1 · the library: the number types as value objects · No `Int`, `Long`, `Float`, `BigNum` or `UnsignedLong` is declared or used, and a `typecase` arm at one is refused on both paths (R-959, F-382). → stays; description to R-959
  - c5 · property · requirement of c1 · the library: the number types as value objects · So `asif` at one of the five is the identity. → stays
  - c6 · property · claim · the library: the number types as value objects · `object Mine extends ZZ32` is refused at load, 'Attempt to extend object type ZZ32'. → stays
  - c7 · property · claim · walk: the load check of a generic beside a plain declaration · Walk's load check reads pairs over the five as over objects, so a valid generic-beside-plain pair at `ZZ64` loads (R-550). → moves to F-252; description to R-550
  - c8 · defect · condition of c7 · walk: the load check of a generic beside a plain declaration · Two kinds of invalid pair load too: a plain declaration with no written return type beside a generic one (R-1044), and two plain lists against the Subtype Rule (R-697). → moves to F-252; description to R-1044, R-697
  - c9 · property · condition of c1 · the library: the number types as value objects · With `NN32` and `RR32`, seven of the eight number types are objects, `QQ` the trait; the prelude declares the same seven (F-388). → stays
  - c10 · pointer · requirement of c1 · the library: the number types as value objects · It builds P-178's one-library half. → stays
  - c11 · tests · evidence of c1, c6 · the library: the number types as value objects · `NumberTypesAreObjectsWalk`, `NumberTypeExtendRefusedWalk`. → stays
  - c12 · pointer · evidence of c1, c7 · the library: the number types as value objects · Detail in `rung-number-objects/REPORT.md`. → stays; copied to F-252
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-arrays.md`, F-379; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: several subjects. Title: the one library and walk declare five number types as value objects, and a program's object below one is refused at load (c1, c6); walk's load check of pairs over them (c7, c8) is F-252's.
- Note: c6 is the opening's second claim (a program's object below a number type is refused at load); on 2026-11-24 it went to F-252 with c7 and c8, which left the opening without its evidence. c3's route (the table in `BuildEnvironments`) stays; its line numbers are the writer's to drop.

## F-421, "The one library's `CMP`, `LEXICO`, `DIVREM`, `DIVMOD` and `isNothing` follow the ..."

- Base: new since 2026-11-24.
- Now: F-421 · split: keeps "the library: integer division and division by zero" (owner F-312) · parts: "the library: order on tuples and comparison values" (1) to F-92, copying 7-9; "both paths: the bare Nothing" (4) to F-21, copying 7, 8 · new since 2026-11-24.
- Claims:
  - c1 · property · claim · the library: order on tuples and comparison values · The one library's `CMP` agrees with `<`, and `LEXICO` at `Unordered` follows the specification's table: a total comparison gives itself, `EqualTo` gives `Unordered`. → moves to F-92
  - c2 · property · claim · the library: integer division and division by zero · `Integral` defines `DIVREM` and `DIVMOD` with their bodies, as the specification gives. → stays
  - c3 · property · mechanism of c2 · the library: integer division and division by zero · `DIVMOD` computes the floor quotient as the truncating quotient stepped down by one where `MOD` and `REM` differ, so it raises `IntegerOverflow` only where the pair does not fit, as at `ZZ32`'s least value `DIVMOD -1`. → stays
  - c4 · property · claim · both paths: the bare Nothing · `Maybe` has the getter `isNothing`, as the specification gives. → moves to F-21
  - c5 · property · condition of c2 · the library: integer division and division by zero · Both pairs throw `DivisionByZero` at a zero divisor, as `DIV` does. → stays
  - c6 · pointer · condition of c2 · the library: integer division and division by zero · The compiler's prelude declares neither pair (P-37). → stays
  - c7 · detail · evidence of c1, c2, c4 · the library: integer division and division by zero · Source: `Library/FortressLibrary.fss`, `Integral`; the specification's `comparison.tex` and `opr-overview.tex` sections. → stays; copied to F-92, F-21
  - c8 · tests · evidence of c1, c2, c4 · the library: integer division and division by zero · Four tests, each part's own: `ExclusionRemainderRungH.fss` and `DivRemDivModWalk.fss`, `LexicoUnorderedWalk.fss`, `MaybeIsNothingWalk.fss`. → stays; copied to F-92, F-21
  - c9 · pointer · evidence of c2, c3 · the library: integer division and division by zero · Detail in `rung-library-numbers-comparisons/REPORT.md` and, for `DIVMOD`'s body, its `SKEPTIC.md`. → stays; copied to F-92
- Overlap:
  - c1: F-92 (`CMP` on tuples gives `Unordered`). Searched `CMP`, `LEXICO`, `Unordered`. c2, c3: F-312 (`REM`, `MOD`), F-306 (`DIV` by zero). Searched `DIVMOD`, `DIVREM`. c4: none found (searched `isNothing`); F-21 holds `Maybe`'s `Nothing`.
- Checks: no finding of 2026-11-24.
- Shape: several subjects. Title: `CMP`, `LEXICO`, `DIVREM`, `DIVMOD` and `isNothing` follow the specification (c1 to c4); one rung's repairs, on three subjects.
- Note: the opening joins five declarations by the rung that repaired them. The entry keeps `DIVREM` and `DIVMOD`, its largest part, beside F-312; `CMP` and `LEXICO` go to F-92, whose subject is then "the library: order on tuples and comparison values"; `isNothing` has no subject of its own and goes to F-21, the entry of `Maybe`'s `Nothing`.
