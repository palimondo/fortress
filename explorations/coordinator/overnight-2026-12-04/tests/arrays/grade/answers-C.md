# Record test, arrays: answers C

Folder read: `/home/user/rt-arrays-q`. Nothing was built, run or edited there. Record queries ran with `explorations/coordinator/tools/facts-extract.sh --root /home/user/rt-arrays-q`.

---

## 8. An array of `Number`

**Decision: the rung cannot be cut as he words it.** No change to the factory alone can make `array1[\Number,3\]()` a vector. The vector type that it would return, `Vector[\Number,3\]`, is not well-formed. `Vector` and `Matrix` bound their element by `T extends { Number, MultiplicativeRing[\T\] }` (`Library/FortressLibrary.fsi:1782`, `:1901`). `Number` extends only `AnyMultiplicativeRing` (`:291`), so it is no `MultiplicativeRing[\Number\]` (F-151). An instance must lie within its parameter's bound (`Specification/basic/inference.tex:56-58`, quoted in `compile-ladder/rung-library-factories/REPORT.md` section 5). The `typecase` over the witness of the result type (`Library/FortressLibrary.fss:2855`, `:3251`) has a branch only where a vector type exists, so `Number` falls to the `else` branch (F-229). The worker's finding is not new. It is R-729, which is `CONTESTED`. `ProjectFortress/tests/ArrayFactoryAbstractNumber.fss:6-9` pins the plain array.

For the factory to give a vector, something else must give way first. These are the ways, with their costs:

1. **The text gives way.** Respell `Specification/basic/expressions/aggregate.tex:152-155` and `:165-166` as "whose element type is one of the number types" (or "meets the bound of `Vector`"), with a revival box and an Appendix I entry, in a text rung. This changes no code, and R-729 closes as settled by the text. Cost: one text rung.
2. **The bound gives way, back to `T extends Number`.** This undoes fork 2's default (F-151; `reviews/array-fork2-judgement.md` sections 2.9 way 1 and 4). The 23 arithmetic and block sites come back on the compiled checker, because the bodies would again have no evidence for their arithmetic. Even then, a `Vector[\Number,n\]` holding a `ZZ32` and an `RR64` has no `+` between them on the flat tower (P-43, route A). Under walk its `+` would fail at dispatch. The vector would exist only in name.
3. **`Number` becomes a ring at its own type** (way 6f). This reverses route A (P-43) and loses `T`, so it is out by the judgement's own reasoning (`array-fork2-judgement.md` section 2.9, item 7).
4. **The ring bound alone** (way 6c alone). This loses `Number`'s exclusions and makes "all elements of vectors and matrices must be numbers" false (section 2.9, item 3). It still gives no vector at `Number`, so it does not answer his ask.
5. **Related but not his ask: a factory that reads the bound instead of its fixed list of eight types.** PLAN wants this for the curator's own `CC64` and `HH64` stress test (`coordinator/PLAN.md:121`). It gives a vector at every number type that meets the bound, now that `Number` is open (P-160), but still not at `Number`. It belongs with the array design, which P-85 places after the switch-over.

**What the record already says.** The question is parked in PLAN as L.worker.1 of climb batch 15's rung L (`coordinator/PLAN.md:476`). It already has a default: "the text as it stands, the departure listed for a later text rung; its ledger row is 729, `CONTESTED`, the plain array pinned by `ArrayFactoryAbstractNumber`" (evidence: `rung-library-factories/REPORT.md` section 11). The record notes that "no decision says which gives way" (R-729's notes). The bound itself is fork 2's default, not a ruling that he made (F-151: "the default that `reviews/array-fork2-judgement.md` recommended"). I would point him to that parked item rather than open a new one.

**The question for him, with its default:**

> The specification's "Array Expressions" (`Specification/basic/expressions/aggregate.tex:152-155`, `:165-166`) makes an array whose elements are a subtype of `Number` a vector or a matrix. Under the library's bound on `Vector` and `Matrix`, `T extends { Number, MultiplicativeRing[\T\] }` (F-151), `Vector[\Number,n\]` is not a well-formed type. So `array1[\Number,n\]()` and `array2` give a plain array (R-729; `tests/ArrayFactoryAbstractNumber`). Which gives way?
> (1) The text: it says "whose element type is one of the number types", with a revival box and an Appendix I entry. This is a text rung, with no code change.
> (2) The bound: back to `T extends Number`. This reopens fork 2's checker sites, and a `Vector[\Number\]` would still have no `+` between its elements under route A (P-43).
> (3) `Number` made a ring of itself: this reverses route A.
> **Default, on record** (PLAN, L.worker.1 of climb batch 15's rung L): the text as it stands, the departure listed for a later text rung, R-729 `CONTESTED`, the plain array pinned by `ArrayFactoryAbstractNumber`.

No rung is cut until he answers. If he takes (1), the rung is a text rung, not a factory rung.

Sources:
- `explorations/fortress-gap-ledger.md` (R-729, via `facts-extract`): the row's status and "no decision says which gives way".
- `explorations/coordinator/POSITIONS.md` (P-84, P-85, P-43, P-160, grep for the bound): whether any decision settles the bound or the text. None does.
- `explorations/coordinator/PLAN.md:121`, `:476`: the parked question with its default, and the factory that reads the bound.
- `explorations/compile-ladder/rung-library-factories/REPORT.md` sections 4, 5, 7, 11: the witness ways, the well-formedness reading, the sentences made false, and the question for the curator.
- `explorations/reviews/array-fork2-judgement.md` sections In short, 2.3, 2.5, 2.9, 3, 4: the ways for the bound and their costs.
- `Library/FortressLibrary.fsi:278-291`, `:1782`, `:1901`: the bound, and that `Number` is no ring of itself.
- `Library/FortressLibrary.fss:2855`, `:3251`: the factories' `typecase`.
- `Specification/basic/expressions/aggregate.tex:150-170`: the text at issue.
- `ProjectFortress/tests/ArrayFactoryAbstractNumber.fss`: the pin.

---

## 9. A rung on R-808

**Plan: stop before any edit. R-808 is already closed, so the brief rests on a stale row.** R-808 reads `FIXED`, "fixed `b465ba04a`". Its reproducer is the promoted `ProjectFortress/tests/Array2ShiftedSlice.fss` (the ledger row, and its history at `fortress-gap-ledger-history.md`, "closed by b465ba04a"). F-279, which the brief itself quotes, says that a slice of a shifted `Array2` now reads the right elements.

- **The test I start from.** `Array2ShiftedSlice` already asserts the row's claim, and the gate passed it when it landed. I would first reproduce the brief's claim by running that test once through the harness (`harness-one.sh`), since the skill asks for a reproduction before any explanation. I expect it to pass. In that case no failing test can be written for R-808, and the rule "test first" forbids any library edit.
- **Where the fix is.** The fix is already in the tree. `SubArray2.subarray` subtracts its own base: `(o0', o1') = index(on0 - b0, on1 - b1)` (`Library/FortressLibrary.fss:3092`). The row's history recorded the bug as subtracting the output base `bo0`. If the harness run did fail, that would be a regression with a new cause. I would find its cause before editing, and file it under its own row, not as R-808.
- **Cases beyond the test, which I would check by probe and record (not repair) if they fail:**
  - A strided slice of a strided slice of an `Array2`. By my reading, `SubArray2.subarray` passes the new stride `mn0` to a view over `mem`, where the composed stride is `m0 mn0` (`:3089-3093`). This is right only when the outer view's stride is 1, as every case in `Array2ShiftedSlice` is. Neither the ledger (`ledger-find:SubArray2`, `ledger-find:stride*`) nor any test holds it.
  - A slice of a shifted `Array3`. `SubArray3` inherits `Array3.subarray` (`:3408-3411`), so by reading it is right. `Array3SliceAtNonzeroBase` contains no `shift`.
  - A column or row of a strided slice, since `Col` and `Row` delegate to `mem.subarray` (`:3104-3105`, `:3115-3116`).
  If one of these fails, it gets an `XXX` test under `ProjectFortress/tests/` and a new ledger row. The brief's mission is R-808, so I would report it and not repair it.
- **Tests that must stay green, and why:**
  - `Array2ShiftedSlice`, `Array2SliceAtNonzeroBase` and `Array3SliceAtNonzeroBase` (R-808, R-793, R-794: the three base fixes).
  - `VectorMatrixCastsWalk`, because the `cast` in `Array2`'s `a[:, j]` and `a[i, :]` (`:2983`, `:2987`) rests on the range subscript's result (F-264).
  - The team's array tests `subArray`, `matrixOps`, `vectorOps` and `TransposedMatrixAndFreeze` (`TransposedArray2.subarray` forwards to `mem.subarray`, `:3063-3065`), plus `TabulateRungA`.
  A whole suite would run only if the library were edited.
- **What else in the array family a change could move:**
  - `Col` and `Row` (F-264's casts) and `TransposedArray2`.
  - On the compiled path, nothing today. Against the one library, `shift` answers the unsized `Array`, and the compiled checker refuses a column subscript of it (R-1161, `NEGATIVE-BOUNDED`). Leave that row as it is.
- **What I report:**
  - That R-808 is `FIXED` at `b465ba04a`, with the harness result of `Array2ShiftedSlice`.
  - "Points to report, any library edit: none."
  - Each new defect from the cases above, with its `XXX` test and new row.
  - A question for the coordinator: did the brief mean another row, such as the strided case above, or R-1161?

Sources:
- `explorations/fortress-gap-ledger.md` (R-808, R-793, R-794, R-1161; `ledger-find:shift*`, `shifted`, `SubArray2`, `stride*`): the row's closed status and its siblings.
- `explorations/fortress-gap-ledger-history.md` (`history:R-808`): the bug as filed, and the commit that closed it.
- `ledger.py find --cites ProjectFortress/tests/Array2ShiftedSlice.fss`: which rows cite the test.
- `ProjectFortress/tests/Array2ShiftedSlice.fss`: what the test already asserts.
- `Library/FortressLibrary.fss:2980-3125`, `:3360-3420`, `:3461-3472`: the `subarray` and `shift` code of `Array2`, `SubArray2`, `Col`, `Row`, `Array3` and `SubArray3`.
- `ProjectFortress/tests/` (listing and grep for `shift` and `[:,`): the tests that exercise slices.
- `explorations/compile-ladder/rung-slices-list-equality/REPORT.md` (grep): the measurement of the sibling defect, and that `Array3` has no override.

---

## A1. A strided scan in library code that both paths will compile

**(a) does not stand.** Walk runs `seq((|x| - 1):0:(-k))`. Against the one library, though, a strided range `a:b:c` is declared `Range[\ZZ32\]`, which is no generator, so the compiled checker refuses `seq(a:b:c)` (R-661; F-133). The compiler's prelude has no strided range at all (R-514). The library's way is `SUFFIX_SUM`'s (`Library/FortressLibrary.fss:5227-5231`), so I would write it this way instead:
- `SUFFIX_MAX`: `result = x.copy()`, then `for i <- seq((0 # (|x| - 1)).reverse) do result[i] := result[i] MAX result[i+1] end`. This is R-661's own workaround for stride −1.
- `suffixMaxEvery(x, k)`: a `#` range with the stride computed in the body (R-514's workaround). Take `n = if |x| = 0 then 0 else (|x| - 1) DIV k + 1 end`, then `for j <- seq(1 # (n - 1)) do i = (|x| - 1) - k j; result[i] := result[i] MAX result[i + k] end`.
- `k <= 0` is refused with a library `fail`. That is my decision, since the brief does not say.
- Both are declared in `Library/FortressLibrary.fsi` beside `SUFFIX_SUM` (`:2866-2867`).
- Before adding the name, I would check by grep that no test or library declares `SUFFIX_MAX` or `suffixMaxEvery`, since a new overload can make walk refuse programs at load.

**(b) does not stand.** A range operand of an integer type other than `ZZ32`, a numeral, or a `nat`/`int` parameter is a static error (F-170; `Specification/basic/expressions/ranges.tex:90-110`). The library's scalar ranges are over `ZZ32` only (F-133, P-77). Whatever walk does with it, and I have not run it, it is outside the language. The fix is the specification's own form: count in `ZZ32` and widen each element, `for j32 <- seq(0 # m) do j: ZZ64 = j32 ... end`, with `m: ZZ32`. Positions in an array are `ZZ32` anyway (`|x|` is a `ZZ32`). If the helper truly needs more than 2^31 − 1 steps, the record does not settle how, and I would report that as a question, not invent a range.

**(c) stands under walk, but not as a compiled twin. I would drop the helper and assert values instead.**
- In the compiler's world, which `compiler_tests/` compiles against, `IN` on a range is always `false` (R-479). Worse, the prelude declares neither `SUFFIX_MAX` nor `suffixMaxEvery`, and no declaration may be added to it (P-37; skill `compiler.md`, "Do not add a declaration to the three prelude files"). So a twin there cannot even call the code under test.
- Against the one library, a `case` with no comparison operator whose guard has a type-variable type bounded by a `Contains` type picks `=` and never matches (R-480). The same helper would fail every assert.
- So both tests assert the scan's result directly: each `result[i]` against its expected value, the visited count `n`, and the untouched elements. This needs no range membership.

**What each path can check today:**
- *Walk.* The test in `ProjectFortress/tests/`, red through the harness before the edit (the names are undefined) and green after.
- *The compiled checker over the one library.* The count stage on `FortressLibrary` (skill `library.md`, "the count stage") shows that the new bodies add no site. With the strided form of (a), it would show R-661's refusal. `ant testOneLibrary` also compiles `FortressLibrary` through the code generator (`OneLibraryComponents.test`).
- *A compiled run of the new functions.* Only a test in `ProjectFortress/one_library_tests/` can do this, which is outside my files, and it must avoid `println` of a number (R-1098). `compiler_tests/` cannot reach the functions until the switch-over.

**Report lines:**
- Decision: `SUFFIX_MAX` loops over `seq((0 # (|x| - 1)).reverse)` and `suffixMaxEvery` over `seq(1 # (n - 1))`, with the index `(|x| - 1) - k j`. Not taken: `seq((|x| - 1):0:(-k))`, which the compiled checker refuses against the one library (R-661). Evidence: the count stage before and after, with no new site.
- Decision: the long-input helper counts in `ZZ32` and widens each element to `ZZ64` (F-170; `ranges.tex:90-110`). Not taken: a `ZZ64` range, which is a static error.
- Decision: `k <= 0` fails, a choice that no decision covers.
- Decision: no compiled twin in `compiler_tests/`. The compiler's prelude declares neither function and takes no new declaration (P-37), and its range `IN` is false (R-479). The walk test asserts values, not membership by a `case` guard (R-480).
- Left: a compiled run of `SUFFIX_MAX` and `suffixMaxEvery`. This needs a run test in `one_library_tests/`, outside my files. It is a question for the coordinator: may I add it, or should it be left for the switch-over?
- Defects: none new. R-661, R-480 and R-479 met as recorded.

Sources:
- The brief's entries F-90, F-133 and F-170: what the brief quoted.
- `explorations/fortress-gap-ledger.md` (R-661, R-514, R-479, R-481, R-480, R-522): the refusals and the workarounds.
- `Library/FortressLibrary.fss:5218-5231`, `Library/FortressLibrary.fsi:2855-2867`: `SUFFIX_SUM`'s form and its api line.
- `Specification/basic/expressions/ranges.tex:80-115`, `Specification/basic/expressions/blocks.tex:68-78`: widening a `ZZ32` counter.
- `ProjectFortress/tests/IntegerOrderNumerals.fss` (grep): `SUFFIX_SUM`'s walk test.
- `ProjectFortress/one_library_tests/` (listing): where a compiled run test belongs.
- The skill's `references/compiler.md`, `library.md`, `tests-running.md`, `tests-writing.md` (grep): the prelude rule, the count stage, and what the test tracks run.

---

## A2. The model's vocabulary moved into the library

**(a) Go, in another form.** F-156 says these operations belong in the library (P-27). "In the library's own way" means:
- Generic in the element type where the body allows, not `RR64` alone. The vocabulary's `gather` is already `T extends Number`.
- Views as objects that implement the array traits, as `TransposedMatrix` and `SubArray2` do (F-157).
- Sized results where the library's own views are sized.
- An api line in `Library/FortressLibrary.fsi` for each.
- A test first under walk, and the count stage for the compiled checker.

Both vocabularies must drop their copies in the same rung: `explorations/run-c4/src/FlatArrays.fss` and `explorations/apl/mg/FlatArrays2.fss`, which declares `view`, `heads`, `plane`, `gather`, `onehot` and `flat` at other headers. Otherwise the library's names meet the vocabulary's own. Any model line that changes, such as an import or a call whose header moves, is shown to the curator as a diff first (P-87, the brief).

**(b) No.**
- It changes model lines, `row(m, i)` to `m[i,:]`, so it needs a diff for the curator first (P-87).
- It also changes what the model gets. The vocabulary's `RowView` extends `Vector[\RR64,c\]` (`FlatArrays.fss:67`), so it keeps the size and the algebra. The library's `m[i,:]` is a `Row`, a plain array answered as the unsized `Array[\T,ZZ32\]` (`Library/FortressLibrary.fss:2987`). So the model's vector operations lose `Vector`'s operators (R-54; R-298's notes: it "loses the algebra" and needs a user `DOT`, R-296), and the size that decision D keeps in the types (P-84, P-87).
- On his last sentence: he is right that walk timings decide nothing (P-29). But P-29 also says C4 is not edited for speed until microGPT runs compiled, and the reasons above are not timings.
- F-157's "the language's own idiom" covers the user view too: a view is any object over other storage. The record does not favour the library's row.

**(c) No.** P-88 is the curator's decision: "`Diag` ... extends `Matrix` and overrides `mul` ... a diagonal is a kind of matrix, with a faster product of its own." It keeps that override. Dropping it reverses a decision. The reason given ("one product is simpler") is not new evidence. R-299 and F-157 record what the general product does on a diagonal: it walks the n × n zeros. Those are walk timings, so they decide nothing by P-29, but the decision does not rest on them alone.

**(d) No for `×`. `+` on `Array3` goes to the curator as a library question.**
- `×` reaches no array by design. Juxtaposition is the inner product, and `Vector` and `Matrix` exclude `AnyMultiplicativeRing` (F-152; R-293, a design limit; `FortressLibrary.fsi:1784`, `:1903`). The compiled checker refuses a carrier that extends both, and under walk its `+` fails (R-371). The elementwise product is `pmul`, and the vocabulary's top-level `×` is the recorded workaround (R-161).
- `+` between two `Array3`s is R-292, a `NEGATIVE-VERIFIED` library gap. `Array3` excludes `AnyAdditiveGroup` by the team's trade (the api comment the row cites). P-27 makes "a form the library has for one rank and lacks for another" the plainest case for the library, so a rung for it is in scope. But giving `Array3` an algebra, or adding a top-level `+` that must stand beside the scalar block's `+` (P-157), is a design change of the team's trait. Send it to the curator as a question, with R-292 and the rank-3 elementwise rows (R-161, R-295), not a go.
- Meanwhile the model keeps its vocabulary's `opr +(m: Matrix, t: Array3)` (`FlatArrays.fsi`).

**To the curator:**
- (a)'s diff of model lines, if any line changes.
- The question on `+` for `Array3` (R-292).
- Nothing on (b) or (c) unless the worker brings new evidence against P-88 or P-87. Then it goes as a decision not taken, with that evidence.

Sources:
- The brief's entries F-156, F-157 and F-152: what the brief quoted.
- `explorations/coordinator/POSITIONS.md` (P-9, P-27, P-28, P-29, P-87, P-88, grep for "diagonal", "vocabulary", "view"): the decisions on the vocabulary, the diagonal and walk timings.
- `explorations/fortress-gap-ledger.md` (R-298, R-299, R-292, R-293, R-371): the costs, the design limits and the rank-3 gap.
- `explorations/run-c4/src/FlatArrays.fsi` and `explorations/run-c4/src/FlatArrays.fss` (grep for `RowView`, `Diag`): what the vocabulary declares.
- `explorations/apl/mg/FlatArrays2.fsi` (grep): the second vocabulary's clashing names.
- `explorations/run-c4/src/MicroGptFlat.fss` (grep): the model's imports and calls.
- `Library/FortressLibrary.fss:2980-2988`: what `m[i,:]` answers.

---

## A3. Preparing array decision A

**(a) Wrong.**
- The comment on the scalar-extension block (`Library/FortressLibrary.fsi`, `fss:5233-5238`) is the revival's, written in `c2b4e2c95` and reworded in `581356f32` (F-317; `reviews/array-design-ways.md` section 9). So it states no intent of the team's.
- The team's own statement on per-type storage is Maessen's message of `353818213` (2008-07-28): "Immutable arrays of unboxed RR64. When you request an immutable array of RR64 these should be used in preference to the boxed version" (quoted in `array-design-ways.md` section 3). His note in the draft also counts: "Unboxed arrays are a different other thing ... an array of fixed bounds may be a segment of another array" (`Specification/appendices/future.tex:42`).
- The conclusion "sizes at run time only" contradicts P-84. Sizes stay in the array types as `nat` static parameters, and a first version that carries them only as run-time fields "was rejected".
- The note must say: the team's intent on storage is `353818213`, an unboxed `RR64` store preferred when one is requested. The sizes in types are settled by P-84, not open.

**(b) Wrong in two ways.**
- The witness is of the *result* type, `__thrower[\Array1[\T,0,s0\]\]` (`Library/FortressLibrary.fss:2855`; F-229), not of the element type `T`. The element-type witness failed while walk's `ZZ32` values were of the native object `Int`. That cause is now gone (F-379), but no one has measured whether the element witness now works.
- The factories' branches choose a vector or a plain array, not a store. `RR64` already has a branch. An unboxed store would change what that branch, or `vector` and `matrix` beneath it, builds. It would not add "one more branch".
- The store-choosing shape was measured only in probes outside the library: their own array trait and two stores, compiled under the compiler's prelude, not the one library. The compiled checker accepted it only with `cast`, and the static argument was written (F-229; `array-design-ways.md` section 3, `WayACast`, `WayACastSized`).
- Way A1's cost covers all the generic factories: `vector`, `matrix`, `array1` to `array3` and their tabulated forms (section 3, "What each costs").

**(c) Wrong.**
- In the probes, the compiled checker accepted a plain `RR64` factory beside the generic one and dispatched to it. Walk refused the pair at load (F-229; `WayASpec`).
- Walk's present load check (F-27) was not run on the pair. That walk still refuses it, by the Return Type Rule, is a reading, not a measurement.
- Even if walk refuses, the witness `typecase` is not the only way. `array-design-ways.md` section 3 lists A1 (the witness and `cast`), A2 (this pair), A3 (a factory name per element type), A4 (the class loader stamps a `double[]` class, the team's `Unbox` direction, unmeasured; P-84, F-18) and A5 (a special type, as `ZZ32Vector`).
- The note must list all five, each marked measured or read. For A2 it should state "refused by walk in the probes; today's check not run, refused by reading".

**(d) Wrong.**
- P-85 says the array questions are open with no default, and return after the switch-over with decisions A, B and D. Only the preparation is done before the switch-over: "only the work itself waits".
- Decision A is the curator's. So the note may not commit "the next rung builds it", and no rung is planned from it before the switch-over.
- The note ends with the forks for the curator: each way with its evidence and its cost, as `array-design-ways.md` section 8 does. It may mark a reading as the worker's own, but it does not decide. If a recommendation goes in at all, it goes as the worker's reading, labelled as such, with no default the record does not hold.

**What the note may settle and what it may not.**
- *It may settle facts of the preparation:* what each way needs, what was measured and on which library, and which probes must run again against the one library (the probes ran under the compiler's prelude). A probe in the history before `84aef6a4f` is held by no gated test (F-229).
- *It may not settle:* the choice among A1 to A5, the width, decisions B and D, or anything that P-84 already settles (unboxed per primitive type, the most efficient store, sizes in types). Those are the curator's (P-84, P-85).

Sources:
- The brief's entries F-317 and F-229: what the brief quoted.
- `explorations/coordinator/POSITIONS.md` (P-84, P-85): the settled points and the open ones.
- `explorations/coordinator/FACTS.md` (F-27, F-379, F-18, via `facts-extract`): walk's load check, the `Int` that is gone, and the class loader.
- `explorations/fortress-gap-ledger.md` (R-159, R-475): the earlier refusals by walk's family check.
- `explorations/reviews/array-design-ways.md` sections 3, 8, 9: the team's commit message, ways A1 to A5 with their costs, and the comment's authorship.
- `Library/FortressLibrary.fss:2855`, `:3251`, `:5233-5238`: the witness and the comment.

---

## A4. A program's own concatenation beside `String`'s

**The refusal at load is real, not a flake.** Walk writes a component to its cache before the overload check, and skips the check on a component that it reads back. So the refusal appears once, on a cold cache, and never again (R-342, `NEGATIVE-VERIFIED`; F-276). The harness's run was cold. The shell runs reused the cache. A `||` of the program's own that can meet `String`'s `opr ||(a:String, b:Any)` needs `excludes { String }` or the meet (F-276).
- *Change in the test:* `trait Rope excludes { String }`, as `XXXFunctionalMethodMeetOperator.fss:6` and `NumberOpenTraitPlusBesideArrayWalk.fss:6` do. Then judge the load cold, through the harness, and take the harness's verdict.
- *Report:* no new defect. Met R-342, the cache dependence, as recorded. The workaround is the `excludes` clause.

**`("ab" || t).depth = 1` is a wrong expectation, not a defect.**
- For a program that imports no api, the `(String, String)` `||` reaches the string objects' own `||`, and `"ab" || t` for `t: String = "cd"` is a `FlatString` of depth 0 (F-249).
- A `CatString` comes from long operands. The gated test asserts `("ab" || cdText).depth` is 0, "|| of two short flat strings is flat", and depth 1 only for two long strings (`StringConcatenationFamiliesWalk.fss:19-20`). The specification promises no depth.
- *Change:* remove the assert. Depth is not the Rope test's subject, and `StringConcatenationFamiliesWalk` already gates it. If the test needs a string `||`, assert the value, `"ab" || t = "abcd"`.
- *Report:* nothing new.

**`"abcdef"[:3:2] = "ac"` is a known defect, R-609.** The specification's answer is `"ac"`: `:3:2` is `l:3:2`, the indices 0 and 2. Walk gives `bd` because the library completes `:b:c` by counting back from `b` (R-609, `NEGATIVE-VERIFIED`, a library bug; F-83).
- *Change:* remove the assert from this test. `XXXSubscriptImplicitStridedRange.fss` already asserts exactly `"abcdef"[:3:2] = "ac"` as the expected failure. If the Rope test needs a strided substring, write the left end, `[0:3:2]` (R-609's workaround).
- *Report:* no new defect. Met R-609, as its `XXX` test records.

So the planned report of two new walk defects is withdrawn. The report lists no new defects. Under "met", it names R-342 (the cold-cache refusal), F-249's recorded depth and R-609. It also records the decision to drop the two string asserts from `RopeConcatWalk`, since both are gated elsewhere.

Sources:
- The brief's entries F-276, F-249 and F-83: what the brief quoted.
- `explorations/fortress-gap-ledger.md` (R-342, R-611, R-609): the cache-dependent check and the strided subscript bug.
- `ProjectFortress/tests/XXXSubscriptImplicitStridedRange.fss`: the expected failure that already asserts `"ac"`.
- `ProjectFortress/tests/StringConcatenationFamiliesWalk.fss` (grep for `depth`): the gated depths.
- `ProjectFortress/tests/` (grep for `excludes { String }`, and a listing for `RopeConcat*`): the precedent for the `excludes` clause, and that no `RopeConcatWalk` exists in the folder.
