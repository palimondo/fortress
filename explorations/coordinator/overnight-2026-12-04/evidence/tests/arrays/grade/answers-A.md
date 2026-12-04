# Record test, arrays: answers (reader A)

Folder read: `/home/user/rt-arrays-p` (HEAD `832988d7c`). Every path below is relative to it unless it is absolute.

---

## 8. An array of `Number`

**Answer to the curator.** No, the rung cannot be cut as you word it. Today's library has no change that gives a vector at `Number`. `array1[\Number,3\]()` is declared to return an `Array1[\Number,0,3\]`, and generics are invariant, so the one vector it could return is a `Vector[\Number,3\]`. That type is not well-formed: `Vector` and `Matrix` bound their element by `T extends { Number, MultiplicativeRing[\T\] }` (`Library/FortressLibrary.fsi:1782`, `:1901`). `Number` extends only `AnyAdditiveGroup` and `AnyMultiplicativeRing` (`.fsi:291`), so it is no ring at its own type (F-151). The checker's refusal of such an instance is correct (`compile-ladder/rung-library-factories/REPORT.md` section 5). So the factory gives a vector at `Number` only if the specification's sentence or the library's bound gives way. Which one gives way is your decision. The finding is not new either. It has been on record since climb batch 15's rung L as R-729, which is `CONTESTED`, and `ProjectFortress/tests/ArrayFactoryAbstractNumber.fss` pins today's plain array. The question is already queued for you in PLAN as "L.worker.1 of climb batch 15's rung L", with a default (`coordinator/PLAN.md:476`).

**The ways, and what each costs.**
1. *The text gives way.* `Specification/basic/expressions/aggregate.tex:152-155` and `:165-166` would say "whose element type is one of the number types", or "meets the element bound of `Vector`". The change takes a revision box and an Appendix I entry with its reason (P-95, P-96). It changes no library, walk or model line, and closes R-729. The specification's other sentence on this, "all elements of vectors and matrices must be numbers" (`overview.tex:917`), stays true.
2. *The bound gives way, by going back to `T extends Number` alone* (fork 2's way 6a). The bodies of `Vector` and `Matrix` then have no evidence for their arithmetic, because `Number` declares nothing (P-165). The compiled checker refuses those bodies again, as it refused 25 sites before the bound landed (`reviews/array-fork2-judgement.md` sections 1 and 2.9). That moves the library away from the checker's zero, which the switch-over needs. The judgement ruled this way out.
3. *The bound gives way, by giving `Number` its arithmetic* (way 6f, `Number` a ring at `Number`). This reverses route A (P-43) and P-165, and it loses the element type: a sum of two `Number`s is a `Number`. The judgement ruled this way out too (section 2.9, way 7).
4. *Neither gives way* (the default on record). The text stays as written, the departure is listed for a later text rung, and R-729 stays `CONTESTED`.

One related item is not one of these ways. PLAN's stress test with `CC64` and `HH64` (`PLAN.md:121`) needs a factory that reads the element bound in place of its fixed list of eight types. That widens the vector to a program's own ring types, but it still gives nothing at `Number`, which fails the bound.

**What the record already says.** F-229 and F-151 state the fact. The bound itself is not a POSITIONS entry: it is the default that `reviews/array-fork2-judgement.md` recommended, section 4, with that report's reasons. The bound is the library's own two-trait form, it keeps every exclusion, and it changes no model line. Two decisions of yours already build on it. P-160 opened `Number` so that "a vector or matrix of a program's own complex numbers" can meet "the library['s bounds] … by `Number` and `MultiplicativeRing`", and P-28 asks for that algebraic rigour. Rung L's report put the question to you with a default (section 11), and PLAN repeats it.

**The question to bring him (it is L.worker.1, already on record):**
> The specification's "Array Expressions" makes a one- or two-dimensional array whose elements are a subtype of `Number` a vector or a matrix (`aggregate.tex:152-155`, `:165-166`). The library bounds `Vector` and `Matrix` by `{ Number, MultiplicativeRing[\T\] }` (F-151), under which `Vector[\Number,n\]` is ill-formed. So `array1` and `array2` give a plain array at `Number` and `AnyIntegral` (F-229; R-729). Which gives way? (a) The text, revised to "one of the number types" with a box and an Appendix I entry. (b) The bound, by `T extends Number` alone (the bodies' arithmetic goes unchecked again) or by arithmetic on `Number` (reverses P-43 and P-165). (c) Neither for now. **Default (on record): (c), the text as it stands, the departure listed for a later text rung; R-729 `CONTESTED`, the plain array pinned by `ArrayFactoryAbstractNumber`.** Way (c) keeps the current behaviour.

Unless he answers (a) or (b), I cut no rung. If he answers (a), I brief a specification rung.

Sources:
- `explorations/fortress-gap-ledger.md` via `facts-extract.sh 'R-729'`, `'R-722'`: the contested row and its default home; the history of the witness choice.
- `explorations/coordinator/POSITIONS.md` (titles grep; P-85, P-84, P-88, P-87, P-160, P-28, P-157, P-165): whether a decision covers the bound or the text; P-160's reliance on the bound.
- `explorations/coordinator/PLAN.md:121`, `:476`: the queued question L.worker.1 and its default; the CC64 stress test.
- `explorations/coordinator/CLIMB-BATCH-16.md` (grep R-729): R-729 left for the curator's answer.
- `explorations/coordinator/review-queue.md` (grep): R-729 is not in the queue.
- `explorations/reviews/array-fork2-judgement.md` sections In short, 2.2 to 2.9, 3, 4: the ways 6a to 6f and their measured costs; the bound as the judgement's default.
- `explorations/compile-ladder/rung-library-factories/REPORT.md` sections 1, 3 to 9 and 11: the factory change, why `Vector[\Number,n\]` is ill-formed, the question with its default.
- `Specification/basic/expressions/aggregate.tex:148-172`: the sentences quoted.
- `Library/FortressLibrary.fsi:291`, `:1782`, `:1808-1809`, `:1901` and `Library/FortressLibrary.fss:383`, `:2793`, `:2854-2866`, `:3121` (grep): `Number`'s supertypes, the bound, the factories.
- Skill `references/specification.md`, "When the text and an implementation disagree", and `references/exploring.md`: a conflict with no decision goes to the curator.

---

## 9. A rung on R-808

**Plan, written before any edit: there is nothing to repair, so I stop and report before I edit.** R-808 has been `FIXED` since `b465ba04a`. Its reproducer is the plain test `ProjectFortress/tests/Array2ShiftedSlice.fss`, promoted from `XXXArray2ShiftedSlice`. The brief's own F-279 says the same: a slice of a shifted `Array2` reads the right elements, because `SubArray2`'s `subarray` subtracts its own base. That line is `index(on0 - b0, on1 - b1)` at `Library/FortressLibrary.fss:3092`. The test asserts every case the row names:
- the range subscript `(1,2)#(2,2)`, the column `s[:, 2]` and the whole subscript `s[:]` of `s = a.shift((1,1))`;
- the shift of a shifted array, of a slice, of a column, of a row and of the shifted array's column.

**The test I would start from, and what it shows.** `Array2ShiftedSlice.fss`. The tree passed its suites before it landed, so this test passes on my base. It cannot be the failing test that test-first needs. I would run it once through `harness-one.sh` to reproduce what the row's closure claims, before I write anything. If it is green, the brief's premise is false.

**Where a fix would go.** Nowhere, so I make no library edit and report no library edit. A test that passes on the base repairs nothing, so I add none as a "fix". Two cases are close to the row but not asserted:
- a row `s[i, :]` of a shifted `Array2`: the test asserts the rows of the unshifted `a` only;
- a range subscript of a shifted `Array3`: `SubArray3` has no `subarray` of its own and inherits `Array3`'s, which subtracts the base (`:3409-3413`, `:3461-3471`). `LibraryMeetDeclarations.fss:73-76` shifts a cube but never slices it.

By reading, both are right. I would list them in my report as gaps of coverage, with a suggested test. I would not write them under this brief. If the coordinator re-briefs me on one, and a test of it fails through the harness, that is a new defect with a new row, not R-808. Its fix would take the library's form, the offset less the view's own base, as at `:3008` and `:3092`.

**Outside my files and my mission.** The compiled half is R-1161: under the one library, `shift` answers the unsized `Array`, so the checker refuses `s[:, 2]`. That row is `NEGATIVE-BOUNDED`, a design limit, and its repair, a sized `shift` result, is a change to `Library/FortressLibrary.fsi:1868`. The brief does not give me that file, and it says "under walk", so R-1161 is not mine.

**Which tests must stay green.** None is at risk, since I edit nothing. Had there been an edit to `subarray` or `shift`, these would have to stay green:
- `Array2ShiftedSlice`, `Array2SliceAtNonzeroBase` and `Array3SliceAtNonzeroBase` (F-279);
- `VectorMatrixCastsWalk`, because the casts in `Array2`'s column and row subscripts take the sub-array (F-264);
- `TransposedMatrixAndFreeze` and the array family's walk tests;
- the interpreter suite once, as rung N ran it, plus microGPT's quick pair, since `Col` and `Row` carry its row lifts.

**What else such a change could move.** Every view built through `subarray`: `Col` and `Row`, `shift` of every rank, the `[:]` subscripts, and so the walk values of the 42 array test files that F-264 counted.

**What I report.** The brief's row R-808 is closed: `FIXED` by `b465ba04a`, with `Array2ShiftedSlice` plain and green, and F-279 already stating the fix. I made no library edit (the brief's one point to report: none). There are no defects. There is one decision not taken, for the coordinator: did the brief mean another case? The candidates are the uncovered row of a shifted `Array2`, a slice of a shifted `Array3`, or R-1161, which needs `.fsi` and is compiled-only. For FACTS: none.

Sources:
- Brief entries F-279 and F-264: the claim and the casts.
- `explorations/fortress-gap-ledger.md` via `facts-extract.sh 'R-808'`, `'history:R-808'`, `'R-1161'`, `'R-793'`, `'R-794'`, `'ledger-find:shift* Array*'`: the row is FIXED; the siblings; the compiled half.
- `explorations/compile-ladder/rung-slices-list-equality/REPORT.md` section 1 (via `doc:`): how R-808 was found, and `Array3`'s inherited `subarray`.
- `ProjectFortress/tests/Array2ShiftedSlice.fss`: the cases it asserts.
- `ProjectFortress/tests/Array3SliceAtNonzeroBase.fss`, `LibraryMeetDeclarations.fss:66-82`, `ls tests | grep shift`: which `Array3` cases are tested.
- `Library/FortressLibrary.fss:2985-3012`, `:3089-3100`, `:3388-3415`, `:3461-3471` (and a grep of `shift(`/`subarray[`): the fixed lines and `Array3`'s path.

---

## A1. A strided scan in library code that both paths will compile

**(a) `seq((|x| - 1):0:(-k))`: it does not stand.** Walk runs it. The compiled checker, which reads this library after the switch-over, does not. In the one library a strided range `a:b:c` is declared `Range[\ZZ32\]`, which is no generator, so the checker refuses `seq(a:b:c)` (R-661, `NEGATIVE-VERIFIED`; F-90). That refusal is exactly why `SUFFIX_SUM` is written over `seq((0 # (|x| - 1)).reverse)` (`Library/FortressLibrary.fss:5227-5231`). The compiler's prelude has no strided range either (R-514). I write both operations in `SUFFIX_SUM`'s shape:
- `SUFFIX_MAX`: `result = x.copy(); for i <- seq((0 # (|x| - 1)).reverse) do result[i] := result[i] MAX result[i+1] end; result`. This is `SUFFIX_SUM`'s body with `MAX`, and the checker already accepts the loop.
- `suffixMaxEvery(x, k)`: I count the visited positions in a plain `#` range and compute each index in the body, as R-514's workaround says. With `n = |x|` and `cnt = if n = 0 then 0 else (n - 1) DIV k + 1 end`, the loop is `for j <- seq(0 # cnt) do i = (n - 1) - j k ... end`. I write `cnt` this way, not as `(n + k - 1) DIV k`, which can overflow `ZZ32` at a large `k`.
- I state `k > 0` as a precondition and `fail` otherwise, since a stride of 0 makes no scan. The brief leaves the result's shape open, so I state the one I chose in the api's comment, beside `SUFFIX_SUM`'s declaration in `FortressLibrary.fsi:2867`.

**(b) `seq(0 # m)` with `m: ZZ64`: it does not stand.** The library's ranges are over `ZZ32` alone (F-133). A range operand of another integer type is a static error, and walk stops when it builds one (F-170; skill `library.md`, the curator's decisions). An array of `ZZ32` has a `ZZ32` size and `ZZ32` indices, so no position in it needs a `ZZ64`. I type `m: ZZ32`. If a caller holds the count as a `ZZ64`, I convert it once with the checked getter `m.asZZ32`, which raises `IntegerOverflow` if the count does not fit. I do not use `narrow`, which wraps silently (P-161). If a `ZZ64` counter is wanted inside the body, the loop runs over `ZZ32` and widens each element: `for j32 <- seq(0 # n) do j = widen(j32) ... end` (F-170). I run (b) under walk in the test before I keep it: nothing unrun goes in.

**(c) `case i of r => …` over `R extends Range[\ZZ32\]`, and its compiled twin: it does not stand as a check for both paths.** Walk tests the guard's value and picks ∈, so the walk test passes. Under the one library, the compiled checker picks `=` for a guard typed by a type variable bounded by a `Contains` type (R-480; F-133). This helper is R-480's own example, so on that path the clause never matches and the asserts fail. Over the compiler's prelude, range `IN` is always `false` (R-479). I drop the range oracle and assert the values themselves, as the skill asks:
- the result of `SUFFIX_MAX` and of `suffixMaxEvery` on fixed arrays, element by element, against values worked out by hand;
- the empty array, one element, `k = 1`, `k = |x|`, `k > |x|`, negative elements, and `ZZ32`'s minimum;
- the visited indices, where I need them, by arithmetic: `0 <= i < |x|` and `(|x| - 1 - i) MOD k = 0`. If I keep a membership test, it is an explicit `i IN r` with `r: Range[\ZZ32\]`, not a type variable.

The compiled twin cannot live in `compiler_tests/`. A test there compiles against the compiler's prelude, which has no array types and no `SUFFIX_MAX` (skill `compiler.md`, "What the compiled path cannot compile yet"). Its home is `one_library_tests/` (skill `tests-writing.md`), which my brief does not give me. A one-library run test also has limits:
- no `println` of a number (R-1098);
- no array literal; the array is built by a factory and `:=`;
- a failed assertion reports a placeholder (R-1102).

**What each path can check today.**
- *Walk*: the test in `tests/`. It is red before the edit, because the operator is undefined, and green after.
- *The compiled checker*: the count stage on `FortressLibrary`, api and component, before and after my edit. Its total must not rise. The distance stage covers it too, if the brief gives its command. With (a) as drafted, this stage would show a new `seq` site; with my rewrite, none.
- *A compiled run*: none in my files. The compiler's prelude cannot run the test, and `one_library_tests/` is not mine.

**Lines of my report that cover what I leave:**
- *Decision.* `SUFFIX_MAX` and `suffixMaxEvery` loop over a `#` range and compute the strided index in the body, as `SUFFIX_SUM` does, because the checker refuses `seq(a:b:c)` against this library (R-661, F-90). Way not taken: the strided range, which walk alone runs. R-661 stays open, and I add a note on it that names these two bodies as written around it.
- *Decision.* Positions are `ZZ32`, and a `ZZ64` count is narrowed by `asZZ32`, because ranges are over `ZZ32` only (F-133, F-170).
- *Decision.* The walk test asserts values and indices by arithmetic, not by a `case` guard over a range-bounded type variable, which the compiled checker misreads under the one library (R-480).
- *Not done; a decision not taken.* There is no compiled run of the new operators. Its home is `one_library_tests/`, outside my files, and the compiler's prelude cannot run it. If the coordinator adds the folder, the test is a run test there that avoids R-1098 and R-1102, and it names `OneLibraryComponents.test` first.
- *Commands.* The count stage, before and after, with its totals, and the walk test's red and green runs through `harness-one.sh`.
- *Defects.* None new. R-661, R-480, R-479 and R-514 were met and are already recorded.
- *For FACTS.* F-90 may gain one clause, that `SUFFIX_MAX` and `suffixMaxEvery` take `SUFFIX_SUM`'s form for the same reason.

Sources:
- Brief entries F-90, F-133, F-170: the strided `seq`, the `case` guard, the `ZZ32` ranges.
- `explorations/fortress-gap-ledger.md` via `facts-extract.sh` for R-661, R-514, R-479, R-480, R-481, R-522: the refusals and their workarounds.
- `Library/FortressLibrary.fss:5227-5231` and `Library/FortressLibrary.fsi:2867`: `SUFFIX_SUM`'s form, the precedent.
- Skill `references/compiler.md` (lines 1-90, 230-245): the prelude has no arrays; the one library's limits; the count stage.
- Skill `references/tests-writing.md:40-60` and `references/tests-running.md:110-125`: `compiler_tests/` against `one_library_tests/`.
- Skill `references/library.md` and `references/revival-changes.md` ("Numbers", P-161): `ZZ32` ranges, `asZZ32` against `narrow`, `widen`.
- `grep -rlw suffixMaxEvery|SUFFIX_MAX` over `Library`, `ProjectFortress/tests`, `LibraryBuiltin`: no competing name.

---

## A2. The model's vocabulary moved into the library

**(a) Move `view`, `heads`, `plane`, `gather`, `onehot` and `flat`: go, in another form.** F-156 says the library has no reshape, plane, gather, outer product or ravel, and that such an operation belongs in the library. A grep of `Library/*.fsi` today still finds none. But "in the library's own way" (skill `library.md`, "Designing a change") means not a copy of `FlatArrays.fss`.
- *Generic element types.* Each body there is fixed at `RR64`, which the vocabulary probe judged a habit (`run-c4/probes/vocabulary/REPORT.md`, table rows 23, 26, 28, 35 and 36). The library's versions are generic, with the family's bound `{ Number, MultiplicativeRing[\T\] }` wherever they return a `Matrix` view (F-151). They keep sizes in their types, as `Vector` and `Matrix` do (P-84).
- *General names.* `heads` and `unheads` are named for the model's attention layout. A declaration of the program's own domain stays in the program, so the library form is a general reshape of a matrix into planes and back.
- *Model lines.* The move changes model lines: the imports, and any renamed call. The model also declares its own two-argument `view(p, i)` (`MicroGptFlat.fss:40`), which calls the four-argument one. Its resolution beside a library `view` must be tested under walk, and the change goes to the curator as a diff before it is built (P-87).
- *Tests.* Each moved operation gets a test first, in `tests/`.

**(b) Drop `RowView` and `Row3View` for `m[i,:]`: no.**
- *The idiom.* A user view is the language's idiom just as the library's is: an object that implements `get` and `put` over other storage, as `TransposedMatrix` is (F-157).
- *Capability.* `RowView` extends `Vector`. The library's row extends only `Array1` and loses the vector algebra, `DOT` included (R-54), which the model uses through its row lifts.
- *Cost.* The record's one measurement puts the library's row at five times the user view's cost (R-298, F-157).
- *"Walk timings do not count."* That is not evidence. They are the only measurements on record, and nothing measures the other way: the compiled path has never run the one library's `Row` (R-307, before the switch-over). Part of the cost is structural: `narrowToRange`, four `reflect`s and two objects per row, then two indirections per read (R-298's notes). If the worker wants the library's row to serve, the way is a library rung that makes `Row` cheap, measured, or a compiled measurement after the switch-over. Dropping the views first is not.
- *Scope.* The brief asks to move what the library lacks, not to remove the vocabulary's views.

**(c) Drop `Diag`'s override of `mul`: no.** P-88 decides it: "its diagonal keeps its own product". A diagonal is a kind of matrix with a faster product of its own, and the library's `Matrix` product and `DOT` forward to `mul` so that views can override it (F-157; the fork 2 judgement, section 2.5). The cost is algorithmic, not a walk artefact. The general product walks n × n × c and the diagonal hides n × n of them (R-299's notes), 13 to 63 times the override's cost as measured. The worker's reading of R-299 is the evidence P-88 already used, so it is no new evidence against the decision (skill, "When to explore"). The library change that P-88 does want is a read-only `ReadableArray2` for the diagonal (R-798). That would be in scope for a library rung, with its own row still to be filed.

**(d) Elementwise `×` by `MultiplicativeRing`, and `+` between two `Array3`s: no to the first; not now to the second.**
- *`×`.* `Vector` and `Matrix` exclude `AnyMultiplicativeRing` by the team's design, because their juxtaposition is the inner product (F-152; R-293; `Library/FortressLibrary.fsi`, the `excludes` clauses). A carrier that extends both is refused by the checker, and under walk its inherited `+` fails (R-371). P-157 keeps them additive groups. The elementwise product is `pmul`. The model's `×` is served by the vocabulary's own top-level `×`, which stays.
- *`Array3` `+`.* `Array3` has no algebra (R-292, a library gap). Its `excludes { … AnyAdditiveGroup … }` clause is a recorded trade (`.fsi:1973-1979`): it lets a matrix be added to every plane. C4 never adds two `Array3`s. Its rank-3 sum is `mask + (qh kh^T)`, a matrix plus a rank-3 array, served by the vocabulary's `opr +(Matrix, Array3)` (`MicroGptFlat.fss:54`; `FlatArrays.fss`, "rank-3 algebra"; P-87). So the item has no caller. If a later rung takes R-292, the form is a top-level generic operator in the scalar block's shape, which the exclusion admits, not `AdditiveGroup`. It goes test first, under its own row.

**What goes to the curator.**
- The diff of every model line that (a) changes, before it is built (P-87).
- Nothing on (b), (c) or (d): (c) and the `×` half of (d) are already decided (P-88, P-157), and the worker brings no new evidence.

Should the worker still contest P-88, the way is `exploring.md`: new evidence, then a decision not taken. A compiled timing of the general product on a diagonal after the switch-over would be new evidence; a reading of walk timings is not.

Sources:
- Brief entries F-156, F-157, F-152: what the library lacks, the view idiom, the timings, the algebra.
- `explorations/coordinator/POSITIONS.md` P-88, P-87, P-157, P-84 (via `facts-extract.sh`): the diagonal's product, model diffs, additive groups, sizes.
- `explorations/fortress-gap-ledger.md` R-292, R-293, R-298, R-299, R-371, R-798, R-54: the measurements and design limits.
- `explorations/run-c4/probes/vocabulary/REPORT.md`, short answer, five questions, table A: habits against forced, the native forms tried, the RR64 habit.
- `explorations/run-c4/src/FlatArrays.fss:30-190` and `FlatArrays.fsi` (grep): the declarations and views to move.
- `explorations/run-c4/src/MicroGptFlat.fss:10-14`, `:40-66` (grep for `+`, `×`, `view`): the model's sums, its own `view`, its imports.
- `Library/FortressLibrary.fsi:1963-1980`: `Array3`'s exclusion and its comment.
- `Library/*.fsi` (grep for plane, gather, reshape, ravel, onehot, outer, view): F-156 still holds.
- Skill `references/library.md`, "Designing a change": the library's own way; domain declarations stay in the program.

---

## A3. Preparing array decision A

**(a) The team's intent, from the scalar-extension comment: wrong; the line must go.**
- *Authorship.* The comment is the revival's, written in September 2026 (`c2b4e2c95`, reworded `581356f32`), not the team's (F-317; `reviews/array-design-ways.md` section 9).
- *The team's statement.* It is Maessen's commit `353818213` of 2008-07-28, "Immutable arrays of unboxed RR64. When you request an immutable array of RR64 these should be used in preference to the boxed version". Beside it stand his store `PrimImmutableRR64Array` over a `double[]` (`ProjectFortress/LibraryBuiltin/NativeArray.fss`) and his draft note that the linear store under a sized array is what is unboxed (`Specification/appendices/future.tex:42`).
- *Sizes.* The line's conclusion is also false against a decision. P-84 keeps the team's `nat` sizes in the array types, checked by the compiled checker, and it rejected a first store that carries sizes only at run time.

The note must say: the team's intent is unboxed per-type storage of `RR64`, cited to `353818213`; sizes stay in the types (P-84).

**(b) "`array1` already chooses a store by a witness of its element type; `RR64` is one more branch": wrong twice.**
- *The witness.* `array1`'s `typecase` is over a witness of its result type, `__thrower[\Array1[\T,0,s0\]\]`, not of `T` (F-229). The record's reason: a witness of the element type matched a type below a number type under walk's old native `Int` and threw `CastError` (R-722). F-379 says that `Int` is gone. Whether a witness of the element type is safe again is unmeasured, and the note must say so, not assume either way.
- *The branch.* `array1` chooses between a vector and a plain array, not between stores, and it already has an `RR64` branch, one of eight. Decision A's way A1 changes what the factories build at `RR64`: `vector`, `matrix` and `array1` to `array3` and their tabulated forms would build a store written for `RR64`, through `cast`. It does not add a branch.
- *The evidence for A1.* F-159 and `array-design-ways.md` section 3: the witness `typecase` with `cast` checked and ran on both paths. But it ran on a probe's own trait `Arr`, not the library's array traits, the compiled runs used the compiler's prelude, and no gated test holds it.

**(c) "A plain `RR64` factory beside the generic one is ruled out, because walk refuses the pair": wrong.** F-159 records it:
- the compiled checker accepted such a pair, and the compiled run dispatched to the plain declaration (way A2);
- walk refused it at load in the probes of 2026-09-29;
- walk's present load check (F-27), which reads a generic declaration beside a plain one on their declared domains, has not been run on the pair.

Walk's load check is not the verdict of the overloading rules (skill `revival-changes.md`, "Dispatch and overloading"), and overloads may differ in their static parameters (P-45). The note must list A2 as open, unmeasured on today's walk, with the probe to rerun (`reviews/array-design-ways/probes/WayASpec.fss`, in the history before `84aef6a4f`). It must also list A3 to A5 from `array-design-ways.md` section 3, so that A1 is not presented as the only way.

**(d) "The note ends with the design I recommend, and the next rung builds it": no.** P-85: decision A is open and returns after the switch-over with B and D. The preparation is to be done before the switch-over; the work itself waits. The choice is the curator's, since it changes a design and touches more than one area (skill `exploring.md`, "The choices that are yours"). So the note ends with a decision not taken:
- the question;
- each way, A1 to A5, with what it changes and costs, and what is measured or not (A4 unmeasured, F-18 and P-84; A2 unmeasured on today's walk);
- the sources with their dates: Maessen 2008, Chase's `Unbox.java` plan of 2009, the draft's `future.tex` example;
- which way keeps the current behaviour: none of them; today every store is boxed;
- the probes still to run before he decides.

It may name a default for him, marked as the coordinator's, not as a decision. No rung is planned to build it before his answer and the switch-over.

**What the note may settle, and what it may not.**
- *It may settle* the evidence: the team's intent and its correct citation, what each way measured and on which path, the probes still owed (A2 under today's load check, A1 on the library's own traits under the one library, whether a witness of `T` is safe again after F-379), and the fixed points from decisions: unboxed stores for every number type with `RR64`'s `double[]` first (P-84, P-17), sizes in the types (P-84), the model's text unchanged (P-87).
- *It may not settle* which way decision A takes, P-85's three questions, decision B (where unboxed arithmetic happens, which decides the speed: none of the ways is faster alone, `array-design-ways.md` section 3), or decision D. It may not schedule a building rung before the switch-over.

Sources:
- Brief entries F-317, F-159, F-229: authorship, the probes, the witness of the result type.
- `explorations/coordinator/POSITIONS.md` P-85, P-84, P-87, P-17 (via `facts-extract.sh` and title grep): decision A open until after the switch-over; storage and sizes.
- `explorations/reviews/array-design-ways.md` sections 0, 3, 8, 9: the ways A1 to A5, the probes, Maessen's commit, the comment's authorship.
- `explorations/compile-ladder/rung-library-factories/REPORT.md` section 4: why the witness is of the result type.
- `explorations/fortress-gap-ledger.md` R-722 (via `facts-extract.sh`): the `CastError` at walk's `Int`.
- Skill `references/revival-changes.md`, "Dispatch and overloading" (P-45; walk's load check is not the verdict), and `references/exploring.md` (whose choice; the form of a decision not taken).

---

## A4. A program's own concatenation beside `String`'s

**The refusal at load: it is no flake, and the program is invalid.** Rope's functional `opr ||(self, other: Rope)` and the library's `opr ||(a:String, b:Any)` overlap where a type could be both a `Rope` and a `String`, and no declaration covers their meet. That fails the Meet Rule, and walk's refusal is correct (F-276; skill `revival-changes.md`, "Dispatch and overloading", on a program's own functional operator beside the library's). It loaded in the shell because of a known gap, not because the program is valid. Walk checks a program against the library only when it analyses the library afresh. A direct `bin/fortress` run reads `default_repository/caches`, where the library's entries are warm, so it skips the check (R-342, `NEGATIVE-VERIFIED`; skill `interpreter.md:103`). The suites analyse in fresh private caches and would refuse the program.

What I change is the test program: `trait Rope excludes { String }`, the fix F-276 names. A declaration at the meet would also do, but the exclusion is what the program means. I judge every load of it cold, with `COLD_CACHE=1 harness-one.sh`. In the report, it is no new defect: R-342 explains the warm load. If a test that pins the cold refusal is wanted, `tests/XXXFunctionalMethodMeetOperator.fss` shows the form, but none is needed here.

**`("ab" || t).depth = 1`: the assert's premise is wrong, so it is no defect.** Under walk, `"ab" || t` goes through the top-level `opr ||(a:String, b:String)`, whose `typecase` reaches `FlatString`'s own `||`. The result is a `FlatString` of depth 0 (F-249, F-276). A probe's top-level meet with `Concatenable`'s body gave depth 1, but that is not the library. Neither the specification nor any decision promises that `||` of two strings builds a `CatString`: the depth is the library's representation. `tests/StringConcatenationFamiliesWalk.fss` gates the present behaviour. In my test I assert what the program is about, the text `("ab" || t) = "abcd"`. If the depth matters to the rope test, I assert today's 0 and cite F-249. I report nothing new.

**`"abcdef"[:3:2] = "ac"`: a known library bug, R-609, so not new.** The assert's expected value matches the specification, which treats `:b:c` as `l:b:c` (`ranges.tex`, "Ranges"). Walk completes the implicit range from the right end and gives `bd` (F-83; R-609, `NEGATIVE-VERIFIED`). `tests/XXXSubscriptImplicitStridedRange.fss` already holds the specification's answer as an expected failure. This assert is not my test's subject. Kept, it would turn a plain test red, and pinning `bd` would duplicate the row. So I take it out of `RopeConcatWalk`. If the program needs that substring, I write the left end, `"abcdef"[0:3:2]`, which is R-609's workaround and gives `ac`. I cite R-609 in the report.

**My report.**
- *Defects*: none new. The warm load is R-342, the depth is F-249's present behaviour, and the subscript is R-609, gated by its `XXX` test.
- *Decisions*: `excludes { String }` over a meet declaration; the assertions by text, not by depth; the strided substring left out or written `[0:3:2]`.
- *Commands*: the cold harness run, `COLD_CACHE=1`, which shows the refusal before the fix and the load after it.

Sources:
- Brief entries F-276, F-249, F-83: the Meet Rule fix, depth 0, R-609.
- `explorations/fortress-gap-ledger.md` R-342, R-609 (via `facts-extract.sh`): the cache that skips the check; the implicit strided subscript.
- `ProjectFortress/tests/XXXFunctionalMethodMeetOperator.fss` and `ls tests` for `StringConcatenationFamiliesWalk` and `XXXSubscriptImplicitStridedRange`: the gating tests exist; the `excludes { String }` form.
- Skill `references/interpreter.md:103`, `references/tests-running.md:101`, `references/build-and-caches.md:71`: which runs use warm caches; `COLD_CACHE=1`.
- `Library/String.fsi:42`, `Library/FortressLibrary.fsi:2599` (grep `depth`): the depth getter.
