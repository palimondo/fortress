# Record test, arrays, answers D

Folder read: `/home/user/rt-arrays-q` (HEAD `832988d7c`). Nothing was built, run or edited there. Every query below was `explorations/coordinator/tools/facts-extract.sh --root /home/user/rt-arrays-q ...`. The skill's `references/records.md` was read first. For A1, A4 and the test layout I also read `compiler.md`, `tests-running.md`, `tests-writing.md`, `interpreter.md`, `library.md` and `exploring.md` under `.claude/skills/fortress-repo/references/`.

---

## 8. An array of `Number`

**Answer to the curator.** The rung cannot be cut as you word it. For `array1[\Number,3\]()` to give a vector, the factory must build a `Vector[\Number,3\]`. Under the bound `T extends { Number, MultiplicativeRing[\T\] }` that `Vector` and `Matrix` carry (`Library/FortressLibrary.fsi:1782`, `:1901`), that type is not well-formed. `Number` is `trait Number extends { AnyAdditiveGroup, AnyMultiplicativeRing }` (`.fsi:291`), and it is no `MultiplicativeRing[\Number\]` (F-151). The specification itself requires an instance to stay within its parameter's bound (`inference.tex:56-58`, `trait-parameters.tex:39-49`, as quoted in rung L's REPORT §5).

The team's factory did give a vector at `Number`: `typecase __thrower[\T\] of () -> Number => vector[\T,s0\]()`, under their own "TODO: fix when Number is covariant". The compiled checker refused that instance at four sites (R-685, FIXED). The witness `typecase` replaced it (F-229). So "make the factory give a vector" means putting back an ill-formed instance that the compiled checker refuses. The departure is already recorded as R-729, `CONTESTED`, and the question behind it is yours and still open (PLAN.md:476, L.worker.1 of climb batch 15). It asks which side gives way: the specification's sentence, or the library's bound. A rung can carry out either answer, but it cannot pick one, and the factory alone settles nothing.

**The ways, and what each costs.**

1. **The text gives way** (the default on record). The sentences stay as they are for now, and the departure is listed for a later text rung. A text rung would then revise "Array Expressions" (`Specification/basic/expressions/aggregate.tex:152-155`, `:165-166`) to "whose element type is one of the number types" (or "a number type that is a ring at its own type"), with a revision box and an Appendix I entry (P-96). Cost: one specification rung. No library, test or model line changes. R-729 closes on the curator's word, and `ArrayFactoryAbstractNumber` already pins the plain array. The team's own margin note beside both sentences already hedges, "can be coerced to a vector" and "can be coerced to a matrix" (`aggregate.tex:157`, `:168`), and Jan's draft spells the selection as overloading by the element type's bound (`Specification/appendices/future.tex:236-246`, via `reviews/array-design-ways.md` §3).
2. **The bound gives way.** `Vector[\Number,n\]` is well-formed only if `Number` gets arithmetic or the bound loses the ring.
   - Way 6a puts back `T extends Number` alone. Fork 2 measured that this leaves the bodies without evidence for their arithmetic: 25 compiled-checker errors (`reviews/array-fork2-judgement.md` §1 and §2.9). It also reverses F-151, which records the default you accepted.
   - Way 6f puts arithmetic on `Number`. It reverses route A (P-43: "`Number` has no catch-all operators").
   - Either way, a `Vector` of `Number` would have elements of mixed number types with no `+` between them on the flat tower. Nothing on record measures what such a vector's operators would do.
3. **A narrower variant, already planned and not an answer at `Number`.** A factory that reads the element bound in place of its fixed list of eight would give vectors to a program's own number types, such as `CC64` (PLAN.md:121; P-160, `Number` opened). It belongs to the array design, which returns after the switch-over (P-85). It narrows R-729 to the abstract types, but `Number` and `AnyIntegral` still fail the bound, so they still get a plain array.

**What the record has said.** Rung L found the conflict and listed it with the default "the text as it stands, the departure listed here, for the gather or a later text rung" (`compile-ladder/rung-library-factories/REPORT.md` §7 and §11). The batch 15 review put it to you as item 7 with the same default (`reviews/batch-15-review.md:349`). PLAN.md:476 still carries it, unanswered. No POSITIONS entry settles it (a grep for "Array Expressions" and "aggregate.tex" finds none). The plan consolidation noted that no review-queue item carries it (`process-engineering/plan-consolidation-2026-11-03/inventory.md:383`; `reviews/item31-drafts.md:37`). As coordinator I would cut no rung now. I would put the question below to you, and add it to the review queue so that it stops falling through.

**Draft question.**
> **"Array Expressions" at `Number` (R-729, L.worker.1 of climb batch 15).** The specification says that a one-dimensional array whose elements are a subtype of `Number` is a vector, and a two-dimensional one a matrix (`aggregate.tex:165-166`, `:152-155`). Under the library's element bound `T extends { Number, MultiplicativeRing[\T\] }` (F-151), `Vector[\Number,n\]` is not a well-formed type, so `array1` and `array2` give a plain array at `Number` and `AnyIntegral` (F-229; `tests/ArrayFactoryAbstractNumber`). Which gives way?
> (1) The text: revise it to "whose element type is one of the number types", with a box and an Appendix I entry, in a text rung. No code changes.
> (2) The bound: drop the ring, which brings back fork 2's 25 checker errors, or put arithmetic on `Number`, which reverses route A, P-43.
> (3) Neither for now: the row stays `CONTESTED`. The planned bound-reading factory (PLAN.md:121, after the switch-over) narrows the departure to the abstract number types.
> **Default on record: the text as it stands, the departure listed for a later text rung** (PLAN.md:476; rung L REPORT §11; batch 15 review item 7). Today's behaviour, the plain array, is kept by (1) and (3).

Sources:
- `explorations/coordinator/tools/facts-extract.sh` queries `R-729`, `R-729+` (parts 1 and 2), `P-84`, `P-85`, `positions:bound` and `positions:Number`: the row, every place that cites it, and the array decisions.
- `explorations/coordinator/POSITIONS.md` (grep, and lines 42, 70 and 72): route A (P-43), P-157, P-160, and the absence of any decision on the sentence.
- `explorations/coordinator/PLAN.md:476` and `:121`: the open L.worker.1 question with its default, and the planned bound-reading factory.
- `explorations/reviews/batch-15-review.md:330-360`: the curator item 7 and its default.
- `explorations/compile-ladder/rung-library-factories/REPORT.md` §1, §4–§7 and §11: the team's original `typecase`, the ways measured, and the specification's sentences made false.
- `explorations/reviews/array-fork2-judgement.md` (In short, §0, §1, §2.5, §2.9 and §4): the cost of each bound.
- `explorations/reviews/array-design-ways.md` §3: Jan's `future.tex` selection.
- `Specification/basic/expressions/aggregate.tex:145-170`: the sentences and the team's margin notes.
- `Library/FortressLibrary.fsi:286-300`, `:1782`, `:1901`, and `Library/FortressLibrary.fss:2793`, `:2850-2868`: `Number`, the bound and `array1` as they stand.
- `ProjectFortress/tests/ArrayFactoryAbstractNumber.fss`: the test that pins the plain array.
- `explorations/coordinator/review-queue-learning-2026-11-05.md` (grep): no item carries R-729.

---

## 9. A rung on R-808

**Plan: stop before any edit. The brief's defect is already repaired, so I report a stale brief.**

The brief's own quoted entry says so. F-279 states that "`SubArray2`'s own `subarray` subtracts its own base, so these read the right elements: a slice of a shifted `Array2`, and the `shift` of a slice, of a column, of a row or of a shifted `Array2`", and it names `Array2ShiftedSlice` (no `XXX`) among its tests. The ledger agrees: R-808 is `FIXED`, "fixed `b465ba04a`", with reproducer `ProjectFortress/tests/Array2ShiftedSlice.fss`. Climb batch 37's rung A made the repair as `c4077b9645` on its branch (`compile-ladder/rung-library-arrays-strings/REPORT.md` §1, item 1). The tree agrees too:
- `Library/FortressLibrary.fss:3075-3096`, `SubArray2.subarray`, reads `(o0', o1') = index(on0 - b0, on1 - b1)`, the object's own base, as `__SimpleSubArray1.subarray` does.
- `tests/Array2ShiftedSlice.fss` asserts the range subscript, the column and the whole subscript of a shifted array. It also asserts the shifts of a shifted array, a slice, a column, a row and a shifted array's column.

The test I would start from therefore exists and, by the record, passes: R-808 was closed against it, so nothing in this repair is left to fail first. My plan is:
1. Run that one test once through `harness-one.sh` on my base. This is the skill's "reproduce before you explain", and that run is the evidence that the brief is stale.
2. Edit nothing in `Library/FortressLibrary.fss`, so the brief's point to report, "any library edit", is not reached.
3. Report to the coordinator:
   - **Decision.** No repair was made. The brief asks to repair R-808, which the record and the tree show as fixed; the alternative, re-editing a fixed line, has no defect to fix. No curator decision is involved.
   - **Defects.** None new.
   - **For FACTS.** None.
   - **Points to report.** Library edit: none.
   - The brief's quoted F-264 is untouched by this work. Its `Col` and `Row` casts stand at `:3093` and `:3104`.

What this family still leaves open, for the coordinator to brief separately if wanted (I would not take any of it under this brief):
- **R-1161** (`NEGATIVE-BOUNDED`): against the one library, `Array2.shift` answers the unsized `Array[\T,(ZZ32,ZZ32)\]`, so the compiled checker refuses `s[:, 2]` in this very test. It is a design limit for the switch-over, not a walk defect.
- **`Array3`'s shifted slices.** Rung A notes that `Array3` "has no `SubArray3` override of this kind, so nothing there was measured or changed" (REPORT §1). Whether a shifted `Array3`'s slice reads right is unmeasured. That is an exploring item, not a known gap.

If the coordinator still wants a rung here, the tests that would have to stay green are the three that F-279 names (`Array2SliceAtNonzeroBase`, `Array3SliceAtNonzeroBase`, `Array2ShiftedSlice`) and `VectorMatrixCastsWalk`, for the `Col`/`Row` casts of F-264.

Sources:
- `facts-extract.sh 'R-808+'` (part 1) and `history:R-808`: the row is `FIXED`, its earlier claims, and rung A's fix line.
- `facts-extract.sh 'R-1161'`: the compiled limit that remains.
- `Library/FortressLibrary.fss:3075-3100`: `SubArray2.subarray` as it stands.
- `ProjectFortress/tests/` (listing) and `ProjectFortress/tests/Array2ShiftedSlice.fss`: the promoted test and its cases.
- `explorations/compile-ladder/rung-library-arrays-strings/REPORT.md` (headings, §1 item 1, and the R-808 lines by grep): what the fix covered and what it did not.
- The brief's own F-279 and F-264 entries.

---

## A1. A strided scan in library code that both paths will compile

**(a) `for i <- seq((|x| - 1):0:(-k)) do ... end` does not stand.** Walk runs it, but against the one library a strided `a:b:c` is a `Range[\ZZ32\]`, which is no generator. So the compiled checker refuses `seq(a:b:c)`, "not applicable to an argument of type Range[\ZZ32\]" (R-661, quoted by F-133). The count stage would show this as a new error in `FortressLibrary`, whose total is 0 today (F-90; the skill's `compiler.md`). `SUFFIX_SUM` was respelled for exactly this reason (`Library/FortressLibrary.fss:5227-5231`). I write it as follows:
- `SUFFIX_MAX`, the library's own stride −1 form: `result = x.copy()`, then `for i <- seq((0 # (|x| - 1)).reverse) do result[i] := result[i] MAX result[i+1] end`, as `SUFFIX_SUM` writes it.
- `suffixMaxEvery`, R-514's workaround (a `#` range, with the stride computed in the body): `n = |x|`, `cnt = if n = 0 then 0 else (n - 1) DIV k + 1 end`, `for t <- seq(0 # cnt) do i = (n - 1) - k t ... end`, with `k ≥ 1` checked first.

This shape also avoids R-522, though (a) did not meet it: `-k` at `k = MIN` overflows, and nothing on record says what a zero stride gives. `SUFFIX_MAX` and `suffixMaxEvery(x, 1)` must agree, and the test asserts that they do.

**(b) `for j <- seq(0 # m)` with `m: ZZ64` does not stand.** The specification's ranges are over ℤ32, and an operand of any other integer type is a static error (F-170). The one library declares `#` and `:` at `ZZ32` only (`Library/FortressLibrary.fsi:2454-2477`; P-77). P-77's own form for a wider counter is to run over a `ZZ32` range and widen each element: `for i <- seq(0 # n) do j: ZZ64 = i ... end`, with `n: ZZ32`. A position in an array needs no more, since the arrays are indexed by `ZZ32` and a JVM array holds at most `ZZ32`'s maximum elements (P-77's reason). If a total needs 64 bits, widen the accumulator, not the counter. I did not run (b). What walk does with `0 # m` at a `ZZ64` is not on record, so I claim nothing about it.

**(c) does not stand on the compiled path, although walk passes it.** `case i of r => ...` with no comparison operator, where `r` is typed by `R extends Range[\ZZ32\]` (and `Range` extends `Contains`, `.fsi:2334`), is R-480's case exactly. Against the one library the checker picks `=` there, so the clause never matches and the compiled twin's asserts fail. Against the compiler's prelude the checker picks ∈, but its range `IN` is always `false` (R-479). Walk picks ∈ (R-480), which is why the walk test passes. I write the helper with the operator spelled out and no type variable: `inside(r: Range[\ZZ32\], i: ZZ32): Boolean = i IN r`. That is the specification's ∈ (`Contains`'s `opr IN`, `.fsi:794`), and it does not depend on how the checker reads a bare `case`.

**The compiled twin also cannot go where the draft puts it.** A test in `compiler_tests/` compiles and links against the compiler's prelude (`tests-running.md`, "Compiled tests"). The prelude has no `SUFFIX_MAX` and must take no new declaration (`compiler.md:34`). It also has no strided range at all (R-514), and its range `IN` is `false` (R-479). A twin there could only test its own copy of the helper, never the library's operator. A program that compiles against the one library belongs in `one_library_tests/` (`tests-writing.md`), which my brief does not list among my files.

**What each path can check today.**
- **Walk.** The harness test in `tests/`, with the rewritten (a), (b) and (c), fails first and then passes. This is the only run of the operators' values.
- **The compiled checker over the library.** The count stage (`explorations/coordinator/tools/checker-count/run.sh`) shows whether `FortressLibrary` stays at 0 with the new declarations. The component and the api must match (the export check). `ant testOneLibrary`, which compiles `FortressLibrary` among its fourteen components, also catches a declaration that the code generator refuses (`library.md`; `tests-running.md:76`).
- **A compiled run of the operators.** Possible only as a `one_library_tests/` run test. It must avoid `println` of a number (R-1098) and an uncaught exception's text (R-1102). Whether the one library's range `IN` and these loops run compiled is unmeasured.

**Report lines for what I leave.**
- *Decisions.* `suffixMaxEvery` loops over `seq(0 # cnt)` with the index computed as `(n-1) - k t`, not over `seq(a:b:c)`. Alternatives: the strided range, which the compiled checker refuses (R-661), and the library's `.reverse` form, which only fits stride 1. Evidence: F-133, R-661, R-514, `SUFFIX_SUM`'s form. `k < 1` is refused; nothing on record defines a zero or negative stride here.
- *Decisions.* The counter is `ZZ32`, widened per element, by F-170 and P-77. A `ZZ64` range is a static error.
- *Decisions.* The walk test's membership helper is `i IN r`, not a bare `case`, by R-480 and R-479.
- *Points to report / not done.* There is no compiled twin. `compiler_tests/` links the compiler's prelude, which lacks `SUFFIX_MAX`, strided ranges (R-514) and a working range `IN` (R-479). The twin belongs in `one_library_tests/`, outside my files. That is a decision not taken, for the coordinator: extend the brief to `one_library_tests/` with a run test there, or leave the compiled run to the switch-over. The default I acted on is to leave it.
- *Commands.* The count stage's result before and after, and `ant testOneLibrary`'s result, each quoted with its command.
- *Defects.* None new. R-661, R-514, R-479 and R-480 were met as recorded.

Sources:
- `facts-extract.sh` queries `R-661`, `R-480`, `R-479`, `R-481`, `R-514`, `R-522` and `P-77`: each limit that the three lines meet.
- `Library/FortressLibrary.fss:5205-5245`: `PREFIX_SUM` and `SUFFIX_SUM`, the library's own form.
- `Library/FortressLibrary.fsi:2454-2477`, `:792-794` and `:2334`: the range operators at `ZZ32` only, `Contains`'s `IN`, and `Range extends Contains`.
- Skill `references/compiler.md` (lines 1-10, 32-60 and 118): the count and distance stages, the prelude rule and the one-library limits.
- Skill `references/tests-running.md:116-120` and `references/tests-writing.md:48-56`: which test folder links which library.
- Skill `references/library.md:40-60`: the checks of a library edit.
- The brief's F-90, F-133 and F-170.

---

## A2. The model's vocabulary moved into the library

**(a) Go, in the library's own form.** F-156 says that these six operations belong in the library, by P-27 and `library.md`; the specification names none of them, so their absence is a limit, not a defect. Conditions:
- Write each in the library's idiom: a view is an object that implements `get` and `put` over other storage, as `TransposedMatrix` is (F-157). Declare each in both `Library/FortressLibrary.fss` and `.fsi`, so that the export check matches them.
- Generalise from `RR64` where the library's form for other types allows it, since P-27 calls a form that exists for one number type and not another "the plainest case". An element type that meets `Matrix` must take the family's bound `T extends { Number, MultiplicativeRing[\T\] }` (F-151). The vocabulary's `gather[\T extends Number, ...\](m: Matrix[\T,r,c\], ...)` (`explorations/run-c4/src/FlatArrays.fsi`) names a `Matrix` that this bound does not admit, so it cannot move as written.
- `flat` is varargs. Against the one library, a varargs declaration beside another of its name with the same number of parameters stops with `OptionUnwrapException` (R-1086, R-1228, per `compiler.md`), so keep its name its own.
- These become top-level library names that every program sees. Check for competing names in the tests and the library first, as rung L's REPORT §6 did.
- Write each test first, under walk. Run the count stage and `ant testOneLibrary` after.
- If the model's lines change (imports, or a signature that the library form changes), the brief and P-87 both ask for the diff first, before it is built.

**(b) No.** `RowView` and `Row3View` stay in the vocabulary:
- **Cost.** R-298 measured the library's `m[i,:]` at five times a six-line user view on the model's row lift (162 ms against 32 ms; 25 ms with the view extending `Vector`). The record's verdict is "the choice is cost, not capability" (F-157; R-298).
- **The worker's discount of walk timings.** These are walk timings, and no compiled measurement exists either way. The cost's cause is structural, not walk's: `narrowToRange`, four `reflect`s, two objects and two indirections per row (R-298's notes). Nothing on record shows the compiled path lifting it. Discarding the only measurement there is would not justify a change to model lines.
- **Capability.** `RowView` extends `Vector[\RR64,c\]` (`FlatArrays.fss:67`), while the library's row is a `Row` extending `Array1`, so it loses `Vector`'s algebra (R-54).
- **Rank 3.** For `Row3View` the library has no counterpart: `Array3` declares only a whole-range subscript and `[_:TrivialOpenRange]`, with no row subscript (`Library/FortressLibrary.fsi:1969-2000`). So "the library already has one" is false at rank 3.
- **Procedure.** Dropping them changes model lines, which is P-87's diff in any case.
- A faster library row would be a library rung of its own (R-298 is a design limit, `POSITIVE-VERIFIED`), measured on both paths. It is not this rung.

**(c) No.** P-88 decides this: "`Diag` ... extends `Matrix` and overrides `mul`, ... so `diag(v) m` scales the rows of `m` without forming the matrix. This is what the type system promises". Without the override the library's product costs 13 to 63 times as much (R-299; F-157). "One product is simpler" is not new evidence against a decision of the curator. The override was measured under walk only (F-157). Its compiled dispatch is a measurement for after the switch-over, not a reason to drop it.

**(d) No, for `×`. For `+` between two `Array3`s, only in another form, and only if the model needs it.**
- **`×`.** `Vector` and `Matrix` exclude `AnyMultiplicativeRing` by design, because their juxtaposition is the inner product (R-293, a design limit; F-152). A carrier of both is refused by the compiled checker, and under walk its inherited `+` fails (R-371). The elementwise product is `pmul`, now on `Matrix` too (R-109, FIXED). The vocabulary's own `×` over `Array[\RR64,I\]` already serves the model. A ring of matrices is P-28's parked algebra work, off the path to microGPT.
- **`+` between two `Array3`s.** `Array3` has no algebra (R-292). Its exclusion of `AnyAdditiveGroup` is a documented trade, and it is what lets an operator between an `Array3` and a lower rank exist (`.fsi:1973-1979`). Giving `Array3` an `AdditiveGroup` reverses that trade.
- **What the model uses.** The vocabulary's api declares no `Array3 + Array3`. Its rank-3 `+` is a matrix added to every plane, `opr +(m: Matrix[\RR64,r,c\], t: Array3[...])` (`FlatArrays.fsi`, "the batched product and the plane-wise sum"). That operator is what "the model adds planes" builds, and it moves under (a)'s terms as a top-level operator.
- **If the worker shows a model line that needs `Array3 + Array3`.** The form is a top-level elementwise operator, not an algebra trait. It must be checked beside the scalar block's generic `+` on both paths (P-157), and walk's load check run cold (`interpreter.md`, R-342). Otherwise it is outside the brief, which covers only what the vocabulary builds.

**To the curator.**
- The model-line diff from (a), when the worker has it, under P-87.
- Nothing else needs his decision. (b) rests on R-298 and R-54, (c) on P-88, and (d) on R-293 and the `Array3` trade.
- I would tell him only that a worker proposed reversing P-88 on a simplicity argument, and that it was declined.

Sources:
- `facts-extract.sh` queries `positions:vocabulary`, `R-298`, `R-299`, `R-292`, `R-293`, `R-371` and `R-109`: the measurements and the design limits.
- `explorations/coordinator/POSITIONS.md:115-116` (P-87 and P-88), `:25-26` (P-27 and P-28), and a grep for "Diag": the decisions on the vocabulary and the library.
- `explorations/run-c4/src/FlatArrays.fsi` (whole) and `FlatArrays.fss` (a grep of objects and `+`): the vocabulary's views, `gather`'s bound and the plane-wise `+`.
- `explorations/run-c4/src/MicroGptFlat.fss` (a grep for `opr +`): whether the model declares a rank-3 `+` itself.
- `Library/FortressLibrary.fsi:1969-2000`: `Array3`, its exclusions and its subscripts.
- Skill `references/compiler.md:40-50`: varargs against the one library.

---

## A3. Preparing array decision A

**(a) Wrong on two counts; replace it.**
- **Authorship.** The comment on the scalar-extension block is the revival's, written in September 2026 (`c2b4e2c95`, `581356f32`), not the team's (F-317; `reviews/array-design-ways.md` §9). It speaks only of the block's declared result, `Array[\T,I\]`: "a static checker sees only Array[\T,I\], so the rank and size of a sized argument are lost to it in the result" (`Library/FortressLibrary.fss:5233-5238`, `.fsi` alike). It says nothing about storage or about where sizes live.
- **Sizes.** "Sizes at run time only" contradicts P-84: the sizes stay in the array types as `nat` static parameters and are checked, and the layered plan, with sizes as run-time fields only, was rejected.
- **What the note must say instead.** The team's own statement on per-type storage is Maessen's commit `353818213`, 2008-07-28, "Immutable arrays of unboxed RR64. When you request an immutable array of RR64 these should be used in preference to the boxed version" (F-317; quoted in `array-design-ways.md` §3). Its store `PrimImmutableRR64Array` over a `double[]` exists, and nothing selects it (`ProjectFortress/LibraryBuiltin/NativeArray.fss:43-52`, per §3). Beside it are Jan's draft note "Unboxed arrays are a different other thing ... an array of fixed bounds may be a segment of another array" (`Specification/appendices/future.tex:42`) and Chase's unused `Unbox.java` plan with the loader's empty stub (§3, "The commits").

**(b) Wrong on the witness, and incomplete on the place.**
- **The witness.** `array1` runs its `typecase` over a witness of its *result* type, `__thrower[\Array1[\T,0,s0\]\]`, not of the element type `T` (F-229; `Library/FortressLibrary.fss:2854-2865`). The element-type witness was tried and threw `CastError` while walk's `ZZ32` values were of the native `Int`, now gone (F-379; rung L REPORT §4, ways 1 and 2). Whether it would work now is not on record.
- **"One more branch".** The `RR64` branch already exists; it builds `vector[\RR64,s0\]()`. An unboxed store would change what that branch, or `vector` beneath it, builds. It is not a new branch.
- **Other factories.** `array1` is not the only factory. The model calls `vector[\RR64,s\]` directly, and way A1 touches `vector`, `matrix`, `array1` to `array3` and their value and function forms (`array-design-ways.md` §3, "What each costs").
- **What is measured.** The shape is measured only in probes outside the library, with their own array trait and stores. Their compiled runs used the compiler's prelude, not the one library. There, the compiled checker refused the uncast `typecase` (a union of the two stores) and accepted it with the `RR64` branch passed through `cast` (F-229; `array-design-ways.md` §3, `WayANoCast`, `WayACast`, `WayACastSized`).
- **What the note must say instead.** "Way A1: the library's result-type witness with `cast`, measured in probes on both paths, not in the library and not under the one library compiled. Way A1 needs a hand-written Java store over `double[]`." It must add that an unboxed store alone buys nothing until decision B unboxes the traffic: 8.9× primitive against 6.4× boxed on the dot product (§3, measured 2026-09-20).

**(c) Wrong; it overstates a probe and drops ways.**
- **The probe.** In the probes, the plain `RR64` factory beside the generic one was *accepted* by the compiled checker and dispatched to the plain one. Walk refused the pair at load *then* (F-229; `WayASpec`).
- **Walk's load check now.** Its present check (F-27, a generic declaration beside a plain one, read on their declared domains) was not run on the pair. By reading, it still refuses the pair by the Return Type Rule. That is a cost of way A2 to measure, not a ruling-out.
- **"The only way".** The witness `typecase` is not the only way. `array-design-ways.md` §3 lists A1 (witness with `cast`), A2 (overloading), A3 (a factory name per element type), A4 (the loader stamps a different class for `RR64`, the team's `Unbox` direction, unmeasured) and A5 (a special type, as `ZZ32Vector`). P-84 also names A4 (P-85; F-18: today the loader only renames the type parameter).
- **What the note must say instead.** "A2: compiled checker yes in the probes; walk refused the pair then and, by reading, still refuses it by the Return Type Rule, unmeasured since F-27." It must list all five ways with their costs.

**(d) Wrong as worded.** P-85: the array design's questions are open with no default. They return after the switch-over with decisions A, B and D. "The whole preparation for the array work is to be done before the switch-over; only the work itself waits." So:
- The note may end with the worker's recommendation, marked as such.
- It may not decide, and "the next rung builds it" is false twice: the work waits until after the switch-over, and the choice is the curator's.
- The note ends with the question in `exploring.md`'s form: the question, each source with its date, each way with what it changes, and which way keeps today's behaviour. It says "no default on record".

**What the note may settle, and what it may not.**
- **May settle**, as preparation: the facts, the measurements and the ways' costs. It may run new probes, for example A1 inside the one library through the count stage, and A2 against walk's present load check. It gathers the team's sources: `353818213`, `future.tex:42` and `:236-246`, `Unbox.java`, `InstantiatingClassloader.java:168-172`.
- **May not settle** the choice among A1 to A5 (P-85), nor reopen what P-84 already decided:
  - every number type that has a Java primitive is stored unboxed, `RR64`'s `double[]` first;
  - sizes stay in the types and are checked;
  - the layered plan was rejected.
- **Must not fold in** decision B (where unboxed arithmetic happens) or decision D (the model's sizes). They are separate decisions (P-85).

Sources:
- `facts-extract.sh 'P-84'` and `'P-85'`: what is decided and what is open.
- `Library/FortressLibrary.fss:5227-5245` and `.fsi:2855-2870`: the scalar block's comment, quoted.
- `Library/FortressLibrary.fss:2850-2868`: `array1`'s result-type witness and its existing `RR64` branch.
- `explorations/reviews/array-design-ways.md` §0, §1, §3, §8 and §9: the ways A1 to A5, the probes, the team's sources, and the comment's authorship.
- `explorations/compile-ladder/rung-library-factories/REPORT.md` §4: the element-type witness's `CastError`.
- Skill `references/exploring.md` (step 11): the form of a decision not taken.
- The brief's F-317 and F-229.

---

## A4. A program's own concatenation beside `String`'s

**The refusal at load is real, not a flake.** It is the Meet Rule check that walk runs only when it analyses the library again. On a warm cache walk skips it (R-342: walk writes a component to its cache before the overload check, and skips the check on a component that it reads back). The skill says the same: "a program that walk refuses with an empty cache runs with a filled one ... To see such a refusal, run with an empty cache, as `COLD_CACHE=1` gives `harness-one.sh`" (`interpreter.md:103`). F-276 gives the rule: a program's own trait with a functional `||` that can meet `String`'s `opr ||(a:String, b:Any)` needs `excludes { String }` or the meet.

**Change in the test:** `trait Rope excludes { String }`, as `XXXFunctionalMethodMeetOperator` writes its traits for the same reason (R-611's notes). The alternative is to declare the meet; the exclusion is simpler, and a rope is not a string. The program must then load in the harness cold. My shell runs, all after the first, proved nothing, because they read the cache.

**Report.** No new defect. I met R-342, as recorded. The row has reproducer "none", so I note that the rung saw it again, and the coordinator may want R-342 to gain a gated reproducer (a `.test` with `load_exception_contains`, run cold).

**Assert 1, `("ab" || t).depth = 1`.** The assert is wrong, and walk is right. F-249: for `t: String = "cd"`, `"ab" || t` is a `FlatString` of depth 0. The top-level `(String, String)` `||` reaches the string objects' own `||`, and `FlatString`'s own `||` flattens. Nothing in the specification says that `||` of two strings builds a `CatString`, so depth 0 departs from nothing.
- **Change.** Drop the representation assert, or assert depth 0 citing F-249 and `tests/StringConcatenationFamiliesWalk.fss`, which gates it. Better still, assert the value: `("ab" || t) = "abcd"`.
- **Report.** Nothing. It is not a defect.

**Assert 2, `"abcdef"[:3:2] = "ac"`.** The assert is right by the specification (`:3:2` is `0:3:2`, the indices 0 and 2). Walk's `bd` is a known library bug, R-609, `NEGATIVE-VERIFIED`. It is held by the expected failure `tests/XXXSubscriptImplicitStridedRange.fss`, which already asserts exactly `"abcdef"[:3:2]` is `"ac"` (F-83).
- **Change.** Remove it from `RopeConcatWalk`, so that my plain test does not fail on a defect it does not test. Where I need the slice, write the left end, `"abcdef"[0:3:2]`, R-609's workaround.
- **Report.** No new defect: R-609 seen, and already recorded by its `XXX` test.

So I report neither assert as a new defect of walk. The report's "Defects" item lists R-342 and R-609 as met and already recorded, and "none new".

Sources:
- `facts-extract.sh` queries `R-342`, `R-609` and `R-611`: the cache skip, the implicit strided subscript, and the precedent `excludes { String }`.
- Skill `references/interpreter.md:103` and `references/tests-running.md:101`: cold versus warm loads in the harness.
- Skill `references/tests-writing.md:45`: how a refusal at load is tested.
- `ProjectFortress/tests/` (listing) and `XXXSubscriptImplicitStridedRange.fss`: the expected failure already holds assert 2.
- `Library/String.fsi` and `Library/FortressLibrary.fsi` (a grep for `depth`): `depth` exists on `String`.
- The brief's F-276, F-249 and F-83.
