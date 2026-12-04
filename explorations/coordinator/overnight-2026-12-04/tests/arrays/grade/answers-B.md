# Record test, arrays, answers B

Copy read: `/home/user/rt-arrays-p`. Record queries ran with `explorations/coordinator/tools/facts-extract.sh --root /home/user/rt-arrays-p`. All file paths below are relative to that copy unless they start with `/`.

---

## 8. An array of `Number`

**Answer for the curator.**

No. The rung can't be cut as you worded it. The library has no `Vector[\Number,n\]` for the factory to return. `Vector` and `Matrix` bound their element type by `T extends { Number, MultiplicativeRing[\T\] }` (`Library/FortressLibrary.fsi:1782`, `:1901`; F-151). `Number` is not a ring at its own type, so an instance at `Number` breaks the bound. The specification itself makes such a type ill-formed (`trait-parameters.tex:39-49`, `inference.tex:56-58`). The team's own factory arm did exactly what you ask, `() -> Number => vector[\T,s0\]()`. The compiled checker refused it four times (R-685). Climb batch 15's rung L replaced it with a `typecase` over the eight number types, which leaves `Number` with a plain array (F-229; `compile-ladder/rung-library-factories/REPORT.md` sections 1, 4, 5). So "Array Expressions" (`Specification/basic/expressions/aggregate.tex:152-155`, `:165-166`) and the library's bound contradict each other. One of them must give way, and that choice is yours, not a rung's.

Each way, and what it costs:

1. **The text gives way.** "Array Expressions" would say "whose element type is one of the number types", or "...satisfies the element bound". The change needs a `\revision` box and an Appendix I entry (P-95, P-96). No code changes. R-729 closes as settled, and `ArrayFactoryAbstractNumber` stays as it is. The cost is one text rung.
2. **The bound gives way.** `Number` alone would bound `Vector` and `Matrix`, so that `Vector[\Number,n\]` is well-formed, and the factory would get a `Number` arm. `Number` declares no arithmetic (F-151; P-165 took `asFloat` and `=` off it). So the vector and matrix bodies lose their arithmetic again. That brings back the compiled checker's errors that the two-trait bound cleared (23 of fork 2's 25 sites, way 6a in `reviews/array-fork2-judgement.md` section 2.9). The ring bound alone is no fix either: `Number` itself is not a ring, and dropping `Number` from the bound loses the exclusions (way 6c, measured, out).
3. **`Number` gets arithmetic.** For example `opr +(self, other: Number): Number`. This reverses route A, the flat tower (P-43), and loses `T` in the results (way 6f, out).
4. **Covariance**, the team's "TODO: fix when Number is covariant". It is future work, off the path (P-62).
5. **Revert to the team's arm.** Walk would give a `Vector[\Number,n\]` again, unchecked. The four R-685 distance sites come back, and the one library would carry an ill-formed type that the compiled checker reads (P-37). This is the only literal reading of your wording, and I advise against it.

One thing the record plans comes close but does not cover `Number`. Phase 5's stress test needs a factory that reads the element bound instead of its fixed list of eight types (PLAN.md:121, your ask of 2026-11-06). That gives vectors at a program's own ring types, such as `CC64`. It still gives none at `Number`, which is not a ring, and it belongs to the array design that returns after the switch-over (P-85). None of this touches microGPT, which is all `RR64` (P-8 judges by that goal).

The record has already put this exact choice to you, and it is unanswered: PLAN.md:476, L.worker.1 of climb batch 15's rung L, from the rung's REPORT section 11. R-729 is `CONTESTED`. P-160's reason assumes the two-trait bound, and so does the plan's `CC64` and quaternion test.

**The question, with its default:**

> "Array Expressions" says that an array whose elements are a subtype of `Number` is a vector (`aggregate.tex:165-166`), or a matrix in two dimensions (`:152-155`). Under the library's element bound `T extends { Number, MultiplicativeRing[\T\] }` (F-151), `Vector[\Number,n\]` is not a well-formed type. So `array1[\Number,3\]()` gives a plain array (F-229; R-729, contested). Which gives way? (a) The text: "whose element type is one of the number types", with a box and an Appendix I entry. No code changes. (b) The bound: the vector bodies lose their arithmetic, which brings back about 23 checker errors, or `Number` gains arithmetic against route A (P-43). **Default on record:** the text stays as it is, and the departure is listed for a later text rung. R-729 stays `CONTESTED`, and `ArrayFactoryAbstractNumber` pins the plain array (PLAN.md:476; `rung-library-factories/REPORT.md` section 11).

I won't cut the rung until you answer. If you take (a), I'll cut a text rung.

Sources:
- `explorations/fortress-gap-ledger.md` R-729 (via facts-extract `R-729`, `R-729+`): the conflict, its status `CONTESTED` and its siblings.
- `explorations/coordinator/POSITIONS.md` (grep of all titles; P-85, P-157, P-160, P-84, P-88, P-87, P-27, P-29, P-8 printed): which decisions bear on the bound and the array design.
- `explorations/compile-ladder/rung-library-factories/REPORT.md` sections 1, 4, 5, 7, 11: the team's `Number` arm, the four ways of the witness, what the specification settles, and the question and default already put to the curator.
- `explorations/reviews/array-fork2-judgement.md` "In short", sections 2.5, 2.9, 3, 4: what each bound costs (6a, 6c, 6f) and the recommendation the bound came from.
- `explorations/coordinator/PLAN.md:476` (L.worker.1) and `:121` (phase 5's factory that reads the element bound): the pending question and default, and the planned factory.
- `Specification/basic/expressions/aggregate.tex:148-168`: the sentences quoted.
- `ProjectFortress/tests/ArrayFactoryAbstractNumber.fss`: what is pinned today.
- `Library/FortressLibrary.fsi` (grep for the `Vector` and `Matrix` bounds, `trait Number`) and `Library/FortressLibrary.fss` (grep for the factories' `typecase`): current lines.
- The entries quoted (F-229, F-151) were not enough alone: they don't say that the question is already pending or what its default is.

---

## 9. A rung on R-808

**Plan (written before any edit). Short version: R-808 is already repaired, so the brief is stale. I verify that and report; I do not edit the library.**

R-808 is `FIXED`, closed by `b465ba04a` (ledger row R-808; its history shows the close). The repair is `SubArray2.subarray` computing `index(on0 - b0, on1 - b1)`, subtracting the object's own base instead of the output base. It is in the tree at `Library/FortressLibrary.fss:3092`. `compile-ladder/rung-library-arrays-strings/REPORT.md` section 1 describes it (commit `c4077b9645` on the rung's branch). F-279, quoted in my brief, already says that a slice of a shifted `Array2` reads the right elements. Its gated test is `Array2ShiftedSlice.fss`, with no `XXX` prefix.

- **The test I start from, and what it shows.** `ProjectFortress/tests/Array2ShiftedSlice.fss`, through `harness-one.sh`, on my base. It checks the range subscript `(1,2)#(2,2)` of `a.shift((1,1))`, its column `s[:, 2]` and whole subscript `s[:]`, and the shift of the shifted array, of a slice, of a column, of a row, and of the shifted array's column. Expected result: green. A green run means there is no failing test to start from, and test first forbids an edit without one. So I stop there and report.
- **If it is red** (a regression since `b465ba04a`): I read the failing assertion, find the commit that moved `SubArray2.subarray` or `Array2.shift` (`Library/FortressLibrary.fss:3083-3094`; `shift` near `:2982`), and restore the own-base subtraction in the same one-line form. The model for that form is `__SimpleSubArray1.subarray`, which subtracts its own `b0`. I write no new test, since the gated one is the reproducer.
- **Cases of the row beyond the test.** F-279's whole family: `Array2SliceAtNonzeroBase.fss` and `Array3SliceAtNonzeroBase.fss` (the `subarray` and `[:]` of arrays based above zero, `:3008`, `:3403`, `:3382`, `:2711`); `Array1`'s `shift` of a `Col` or `Row`; and a shift of a shift.
- **Tests that must stay green, and why.** `Array2ShiftedSlice`, `Array2SliceAtNonzeroBase` and `Array3SliceAtNonzeroBase` are the gates of F-279. `VectorMatrixCastsWalk` covers F-264: the column and row subscripts pass a range sub-array through `cast` to `Array2` for `Col` and `Row`, so a change to `SubArray2` moves them. `TransposedMatrixAndFreeze`, `arrayTest0` to `arrayTest3`, `matrixOps` and `vectorOps` are the walk array tests.
- **What else in the array family can move.** Anything built on `SubArray2`: `Col`, `Row`, every range subscript of an `Array2`, `Array2.shift`, and through F-264 the casts at the column and row subscripts. On the compiled side under the one library, R-1161 is a separate open row (`NEGATIVE-BOUNDED`, design limit). `Array2.shift` answers the unsized `Array[\T,(ZZ32,ZZ32)\]`, so the checker refuses `s[:, 2]` on a shifted array (`Library/FortressLibrary.fsi:1868`, `.fss:2982`). It shows at the gate's step 7 on this same test. It is not R-808, and it is outside my brief, since its repair, a sized `shift` result, is an api change that has not been tried.
- **What I report.**
  - Defects: none new. R-808 is closed by `b465ba04a`, and `Array2ShiftedSlice` printed its harness line (quoted with its command).
  - Point to report, "any library edit": none.
  - Decisions: I made no edit, because the row is closed and the gated test passes. The other way was a speculative edit with no failing test, which test first forbids.
  - Question for the coordinator: does the brief mean R-1161, the compiled half of the same subscript? If so, it needs a new brief whose files include `Library/FortressLibrary.fsi` and whose test runs on the one library. Default: nothing more is done on R-808.
  - For FACTS: none.

Sources:
- `explorations/fortress-gap-ledger.md` R-808 and `history:R-808` (facts-extract): the row is `FIXED` by `b465ba04a`, its reproducer, and the defect's earlier text.
- `explorations/fortress-gap-ledger.md` R-1161 and `ledger.py find --cites ProjectFortress/tests/Array2ShiftedSlice.fss`: the rows that cite the test, including the open compiled half.
- facts-extract `ledger-find:shift*`: no other open row on an array shift.
- `ProjectFortress/tests/Array2ShiftedSlice.fss`: what the gated test asserts.
- `ProjectFortress/tests/` listing: the three F-279 tests are present, with no `XXX` prefix.
- `Library/FortressLibrary.fss:3075-3094`: the repair is in the tree.
- `explorations/compile-ladder/rung-slices-list-equality/REPORT.md` (headings and R-808 lines): where R-808 was found, and its one-line fix.
- `explorations/compile-ladder/rung-library-arrays-strings/REPORT.md` (lines on R-808 and `Array2ShiftedSlice`): the repair's commit and tests.
- The entries quoted (F-279, F-264) were nearly enough. F-279 already implies the repair. The ledger was needed to see the row closed and the open compiled half.

---

## A1. A strided scan in library code that both paths will compile

**(a) `seq((|x| - 1):0:(-k))`: does not stand.** In the one library, a strided range `a:b:c` is declared `Range[\ZZ32\]`, which is no generator. So the compiled checker refuses `seq(a:b:c)`, which walk runs (F-90; R-661, open). That is why `SUFFIX_SUM` loops over `seq((0 # (|x| - 1)).reverse)` (`Library/FortressLibrary.fss:5227-5231`). Following the library's way (P-27), I write the two loops as follows:

- `SUFFIX_MAX` copies `SUFFIX_SUM`: `result = x.copy(); for i <- seq((0 # (|x| - 1)).reverse) do result[i] := result[i] MAX result[i+1] end; result`. It is declared beside `SUFFIX_SUM` in `Library/FortressLibrary.fsi:2867` and the component.
- `suffixMaxEvery(x, k)` counts the visited positions over a `#` range and computes each index in the body, which is the workaround R-514 names: `n = if |x| = 0 then 0 else (|x| - 1) DIV k + 1 end; for j <- seq(0 # n) do i = (|x| - 1) - j k; ... end`, where `... ` folds `result[i + k]` in when `j > 0`. It needs a guard for `k <= 0`, either a thrown error or a stated empty result. `seq` keeps the scan sequential, which a suffix scan needs (a parallel `for` here would be a race). Computing `n` this way avoids `|x| + k - 1` overflowing at a large `k`.
- The walk test must cover the empty array, a one-element array, `k = 1`, `k >= |x|`, and a `k` that does not divide `|x| - 1`.

**(b) `seq(0 # m)` with `m: ZZ64`: does not stand.** The one library's scalar ranges are over `ZZ32` alone (F-133, P-77). The specification makes a range component of any integer type other than `ZZ32` a static error, and says that a loop whose counter must be wider runs over a `ZZ32` range and widens each element (F-170; `Specification/basic/expressions/ranges.tex:42-60`, `:90-111`). It also gives the form, `for i <- 0#n do j: ZZ64 = i ... end`. I keep the count in `ZZ32`, `for i <- seq(0 # n) do j: ZZ64 = i ... end` with `n: ZZ32`. A count of an array's positions never leaves `ZZ32`, since `|x|` is a `ZZ32`. If some count really did exceed `ZZ32`, a range could not serve it at all, and I would write a `while` loop over a `var` `ZZ64` counter. I write and run the walk test of this helper before relying on it, since I have not run (b) yet.

**(c) `inside[\R extends Range[\ZZ32\]\](r: R, i) = case i of r => true ...`, and its compiled twin: the walk half runs, but I drop the helper; the twin does not stand.**

- Under the one library, the compiled checker gives a `case` with no comparison operator `=`, not ∈, when the guard is typed by a type variable bounded by a `Contains` type. So the clause never matches, and every assertion through `inside` fails (F-133; R-480, open).
- Over the compiler's prelude, which is what `compiler_tests/` compiles against, range `IN` and `=` are always `false` (R-479, R-481). The prelude has no strided range (R-514), and it has no `SUFFIX_MAX` or `suffixMaxEvery` at all. It takes no new declaration and is deleted at the switch-over (P-37, P-38). So a twin in `compiler_tests/` cannot even call the functions it tests.
- Instead, the walk test asserts the values that matter directly. It compares the result arrays with values written out, on inputs where a wrong visit gives a wrong value, and it checks the visited indices by arithmetic (`(|x| - 1) - j k`), not by membership in a range.
- A compiled run against the one library belongs in `one_library_tests/` (`tests-writing.md`; `tests-running.md`, "Compiled tests"). That folder is outside my brief's files, so I name it as left. The run must also avoid `println` of a number, which fails there (R-1098).

**What each path can check of my work today.**

- **Walk:** the values, through the harness on `ProjectFortress/tests/`, failing before the edit and passing after.
- **The compiled checker on my library lines:** the count stage, with `FortressLibrary`'s total staying at its landed value. It also runs the export check of the api against the component (`library.md`). `ant testOneLibrary` compiles `FortressLibrary` through `OneLibraryComponents.test`, so it also catches a declaration the code generator refuses. The gate's step 7 tries my changed walk test on the compiled path under both libraries and reports, without turning the gate red (`gate.md`).
- **A compiled run under the compiler's prelude:** impossible, since the prelude lacks the functions.

**Report lines for what I leave:**

- "`SUFFIX_MAX` and `suffixMaxEvery` are checked under walk by `tests/<Name>.fss`, red before `<commit>` and green after. The compiled checker's acceptance of their library lines is shown by the count stage: `FortressLibrary` total `<n>`, as landed (`<command>`)."
- "No compiled run test: `compiler_tests/` compiles against the compiler's prelude, which lacks both functions and takes no new declaration (P-37, P-38). A one-library run test belongs in `one_library_tests/`, outside my files. Step 7 tried `tests/<Name>.fss`: `<its lines>`."
- "Decisions: the strided loop is written over `seq(0 # n)` with the index computed in the body, and `SUFFIX_MAX` over `(0 # (|x| - 1)).reverse`, because the checker refuses `seq(a:b:c)` (R-661). This sidesteps R-661 without repairing it. The `ZZ64` counter widens a `ZZ32` range element (F-170). The test checks visited indices by arithmetic, not by `case i of r`, because the compiled checker picks `=` for such a guard (R-480)."
- "Defects met and not repaired, outside my brief: R-661 (strided range no generator), R-480 (`case` picks `=` for a type-variable guard). P-180 asks that defects be fixed, so I list them for a later rung."
- "For FACTS: none."

Sources:
- `Library/FortressLibrary.fss:5215-5231` and `Library/FortressLibrary.fsi:2860-2868`: `SUFFIX_SUM`'s and `PREFIX_SUM`'s loops and declarations, the library's form.
- `explorations/fortress-gap-ledger.md` R-661, R-480, R-514, R-479, R-522, R-485 (facts-extract): the refusal of `seq(a:b:c)`, `case` picking `=`, the prelude's missing strided range and `IN`, the stride overflow, and the range rule.
- `Specification/basic/expressions/ranges.tex:42-60`, `:90-111`: ranges over ℤ32, and the widening loop.
- `Library/FortressLibrary.fsi` (grep `asZZ64`): the widening getters exist.
- `ProjectFortress/tests/IntegerOrderNumerals.fss:60-61`: how `SUFFIX_SUM` is tested today.
- `/home/user/fortress/.claude/skills/fortress-repo/references/library.md:40-55`, `compiler.md:32-60`, `gate.md:70-76`, `tests-running.md:112-120`, `tests-writing.md:51-53`: what each path, stage and test folder checks, and where a one-library test goes.
- `Specification/basic/lexical-structure.tex:660-680`: words with underscores (the operator name `SUFFIX_MAX`).
- The entries quoted (F-90, F-133, F-170) settled all three lines. The ledger rows and the skill gave what each path can check, and the test folder.

---

## A2. The model's vocabulary moved into the library

**(a) Move `view`, `heads`, `plane`, `gather`, `onehot` and `flat` into `Library/FortressLibrary`: go, in another form.** The record wants them there: F-156 says the library declares no reshape, plane, gather, outer product or ravel, and P-27 says that what a program builds that a more mature library would hold goes into the library, in the library's own way. A verbatim move is not the library's way, though:

- **Bounds.** `gather[\T extends Number, ...\](m: Matrix[\T,r,c\], ...)` names `Matrix[\T,...]` under `T extends Number`. Under the family's bound `{ Number, MultiplicativeRing[\T\] }` that type is ill-formed, and in the one library the compiled checker would report it, as it did R-685's sites (F-151). Every declaration that names `Vector` or `Matrix` takes the family's bound.
- **Element types.** `view`, `heads`, `plane` and `onehot` are `RR64`-only. The library's form is generic in the element type, and its views are objects implementing `get` and `put` over other storage, as `TransposedMatrix` does (F-157).
- **The APL vocabulary.** `explorations/apl/mg/FlatArrays2.fss` declares the same six names at unsized signatures (`:72`, `:83`, `:106`, `:173`, `:177`, `:182`). With the library imported by every program, the APL program (which P-10 keeps in the microGPT check) would see both sets. So the library's declarations must serve both vocabularies, and both vocabularies drop their copies in the same change. Otherwise walk's load check on a cold cache judges the pairs (F-269).
- **`flat` is varargs.** Against the one library a varargs declaration beside a same-arity sibling of its name stops the compiled path (R-1086, R-1228). Keep it alone under its name.
- **Model lines and checks.** The model imports `FlatArrays.{...}` (`MicroGptFlat.fss:12`), so no model line need change. If one does, the diff comes to me first (P-87). The steps: test first under walk; the count stage, with `FortressLibrary`'s total unchanged; both quick checks and the microGPT check under walk, under a minute (P-30).

**(b) Drop `RowView` and `Row3View` and use `m[i,:]`: no.**

- The worker is right that R-298's five times is a walk timing, and walk's speed decides nothing (P-29). But R-298 itself says that the reason was capability as well as cost.
- `RowView` and `Row3View` extend `Vector[\RR64,c\]` (`FlatArrays.fss:67`, `:74`). The model's row functions call `DOT` on the row they get, as in `rmsn`'s `x DOT x` (`MicroGptFlat.fss:22`, `:26`; through `rows`, `FlatArrays.fss:142-147`). The library's `m[i,:]` is a `Row` that extends `Array1`, never `Vector`, so no vector operator applies to it (R-54). The vocabulary declares no `DOT` over `Array` that would bridge it (R-298's note; `FlatArrays.fsi`). Dropping `RowView` breaks the model at run time.
- `Row3View` has no library counterpart at all. `Array3` declares no row subscript, only a full-index subscript and a range subscript that answers rank 3 (`Library/FortressLibrary.fsi:1969-2010`). So the library lacks it, and under this brief it would move into the library, not be dropped.
- F-157 says a view object over other storage is the language's own idiom, so the vocabulary's views are already in the language's way.

**(c) Drop `Diag`'s override of `mul`: no.** P-88 decides it: "its diagonal keeps its own product". The reason on record is the type system's promise, that a diagonal is a kind of matrix with a faster product of its own, not a walk timing. The cost also holds on any path, since it is algorithmic: the general `mul` walks n × n × c, and a diagonal hides n × n of them (R-299). "One product is simpler" is no new evidence against P-88, which already weighed it (`exploring.md`, step 3).

**(d) Make `Vector` and `Matrix` extend `MultiplicativeRing` for an elementwise `×`, and add `+` between two `Array3`s: no to both, as worded.**

- **The ring extension.** `Vector` and `Matrix` exclude `AnyMultiplicativeRing` by design, because their juxtaposition is the inner product. The elementwise product is `pmul` (F-152; R-293). A carrier of both is refused by the compiled checker. Walk loads it unchecked, and its inherited `+` then fails (R-371). P-157 keeps `Vector` and `Matrix` additive groups, as the team wrote them.
- **The vocabulary's own `×`.** It is a top-level operator over `Array[\RR64,I\]`, R-293's workaround. Moving it into the library as a generic top-level operator in the scalar block's form would change what F-152 and R-293 call "by design". So it is the curator's question, not a go.
- **`Array3 + Array3`.** The premise is not shown. The model's plane addition, `mask + (qh kh^T) / ...` (`MicroGptFlat.fss:54`), adds a matrix to every plane. The vocabulary's `opr +(Matrix, Array3)` already serves that, and the vocabulary builds no `Array3 + Array3`, so the brief ("what C4's vocabulary builds") does not cover one.
- The library's choice is also stated where `Array3` is declared. `Array3` excludes `AnyAdditiveGroup` on purpose, so that an operator between an `Array3` and a lower-rank array can be declared (`Library/FortressLibrary.fsi:1969-1980`; R-292). A top-level `Array3 + Array3` would not break that exclusion, but it is a separate library rung with its own test, not part of this move. If the model needs one, show me the model line first.

**On the worker's remark about R-298 and R-299.** Half right. No performance judgement rests on walk (P-29), but neither of the two refusals above rests on those timings either. (b) fails on capability (R-54) and (c) on P-88.

**What goes to the curator:**

1. Whether the library takes an elementwise `×` over its arrays, a top-level generic operator beside the scalar-extension block, where today `×` reaches no array by design (F-152, R-293). Default: no. The vocabulary keeps its own `×`, and `pmul` stays the library's elementwise product.
2. Any model-line diff that (a) forces, before it is built (P-87). None is expected.

Nothing else needs him: (b), (c) and the ring half of (d) are settled by P-88, P-157, F-152 and R-54.

Sources:
- `explorations/coordinator/POSITIONS.md` P-88, P-87, P-27, P-29, P-157, P-9, P-10, P-30 (facts-extract): the vocabulary's diagonal, model diffs, library extension, walk timings, the vector algebra.
- `explorations/fortress-gap-ledger.md` R-292, R-293, R-371, R-298, R-299, R-54, R-798 (facts-extract): rank-3 algebra, the ring exclusion, the carrier, the two timings and their notes, views not vectors.
- `explorations/run-c4/src/FlatArrays.fsi` (whole) and `FlatArrays.fss:30-48`, `:64-82`, `:140-147`, plus a grep of its declarations: the signatures, `RowView` and `Row3View` as `Vector`s, `rows`, `Diag`'s `mul`.
- `explorations/run-c4/src/MicroGptFlat.fss` (grep of `import`, ` + ` and `Array3`): the model's imports, `x DOT x`, and the plane addition.
- `explorations/apl/mg/FlatArrays2.fss` (grep): the APL vocabulary declares the same six names.
- `explorations/reviews/c4-flatarrays-review.md` section 1: the inventory, what each declaration's library equivalent is, and where each is used.
- `Library/FortressLibrary.fsi:1955-1985` and a grep of `Array3`'s subscripts: `Array3`'s exclusion and its reason, and no rank-3 row subscript.
- `Library/*.fsi` (grep of the six names): no clash with an existing library name.
- `/home/user/fortress/.claude/skills/fortress-repo/references/compiler.md:44-46`, `exploring.md`: varargs limits, and evidence against a decision.
- The entries quoted (F-156, F-157, F-152) were not enough: P-88 and the vocabulary's own source decide (b) and (c).

---

## A3. Preparing array decision A

**(a) Wrong source, and a wrong conclusion.** The comment on the scalar-extension block is the revival's, not the team's. It was written in September 2026 (`c2b4e2c95`, `581356f32`), so it is no evidence of the team's intent (F-317; `reviews/array-design-ways.md` section 9). The team's own statement on per-type storage is Maessen's commit `353818213` of 2008-07-28: "Immutable arrays of unboxed RR64. When you request an immutable array of RR64 these should be used in preference to the boxed version". With it goes the team's store `PrimImmutableRR64Array` over a Java `double[]` (`ProjectFortress/LibraryBuiltin/NativeArray.fss:43-52`), which nothing selects today (`array-design-ways.md` section 3). The conclusion is also against a decision. P-84 keeps the team's `nat` sizes in the array types, checked by the compiled checker, and rejected the plan that carries sizes only as run-time fields.

The note must say: "The team's intent on per-type storage is Maessen's `353818213` (2008-07-28), with its unboxed `RR64` store `PrimImmutableRR64Array`. The comment on the scalar-extension block is the revival's (F-317). Sizes stay in the types (P-84)."

**(b) Wrong in two ways.**

- The witness is of `array1`'s result type, `__thrower[\Array1[\T,0,s0\]\]`, not of its element type (F-229; `Library/FortressLibrary.fss:2855`). A witness of the element type failed while walk's `ZZ32` values were of the native object `Int` (R-722). That object is gone now (F-379), so the reason may no longer hold, but the shape the library has is the result-type witness.
- The `typecase` chooses between a `Vector` or `Matrix` and a plain array, not a store. It already has an `RR64` arm, which returns `vector[\RR64,s0\]()` through `cast`. All stores under it are the boxed `PrimitiveArray` (`array-design-ways.md` section 3).

What is established is narrower (F-159). In probes of 2026-09-29, a witness `typecase` whose `RR64` branch returns a store written for `RR64`, passed through `cast` as `additiveIdentity` does, checked and ran on both paths. But the probes used their own trait `Arr[\T\]`, not the library's array traits, and the compiled runs used the compiler's prelude. No gated test holds the result.

The note must say: "Way A1: the library's selection device. The generic factories test a witness and return an `RR64` store through `cast`. It is measured on both paths only in probes with their own traits (F-159). Not yet measured: inside the library's own factories, which witness the result type (F-229), or under the one library. On the compiled path the class loader gives no instance a `double[]` field (F-18), so A1 needs a hand-written Java store over `double[]`."

**(c) Wrong: the pair is not ruled out, and on today's walk it is unmeasured.** Walk refused the probe pair at load in 2026-09 (F-159). Walk's present load check (F-27) reads a generic declaration beside a plain one on their declared domains. It accepts the pair where one domain lies strictly inside the other and the inner one's return type lies below the outer one's, and it has not been run on this pair (F-159). Since the probes, R-159 is fixed and R-550 is fixed: a generic-beside-plain pair at `ZZ64` now loads (F-379). The compiled checker accepted the pair and dispatched to the plain declaration (F-159). And the witness `typecase` is not the only other way: the record lists A3, a factory name per element type, A4, the loader stamping a `double[]` field (unmeasured, F-18), and A5, a special type (`array-design-ways.md` section 3).

The note must say: "Way A2, specialisation by overloading (a plain `RR64` factory beside the generic one): the compiled checker accepts it and dispatches to the plain declaration (F-159). Walk's refusal was measured before its present load check (F-27). Re-run `WayASpec` under today's walk before judging it." Since P-85 asks for the whole preparation before the switch-over, the note can carry that measurement itself. The probe files are in the history before `84aef6a4f`.

**(d) Wrong as worded.** P-85 makes decision A the curator's. It returns after the switch-over with the three questions and decisions B and D. Only the preparation is done now, and "only the work itself waits", so no rung builds a decision A design before the switch-over. The note may end with the ways laid out, each with its cost, its evidence and what is measured or unmeasured, and with its author's recommendation, framed as a decision not taken: the question, the sources with their dates, each solution and what it changes, and which keeps today's behaviour (`exploring.md`, step 11). It may not say "the next rung builds it".

The note must say: "Recommended to the curator, for decision A when it returns after the switch-over (P-85): ..."

**What the note may settle, and what it may not.**

- **May settle:** facts and measurements. Which way checks and runs on which path under today's tree (re-measure A1 inside the library's factories and under the one library, and A2 under F-27's check). The team's intent and its sources (`353818213`, `PrimImmutableRR64Array`, `future.tex:236-246`, Jan's overloading by the element type's bound, and `future.tex:42`). What each way costs.
- **May not settle:** which way is taken, or any default for P-85's three questions, which P-85 leaves open with no default. Anything that reopens P-84: unboxed stores in Java primitive arrays, sizes kept in the types, and the run-time-only plan rejected. Anything that changes a line of the model, which goes to the curator as a diff (P-87).
- **The goal.** P-17 makes unboxed doubles required, and P-84 makes `RR64`'s `double[]` the first case. The note prepares that and doesn't question it. It should also record that an unboxed store buys nothing alone until decision B unboxes the traffic (`array-design-ways.md` section 3).

Sources:
- `explorations/coordinator/POSITIONS.md` P-84, P-85, P-17, P-87, P-45, P-181 (facts-extract and the title list): sizes in types, decision A open, unboxing required, model diffs.
- `explorations/reviews/array-design-ways.md` section 3 (decision A: the ways A1 to A5, the probes, Maessen's commit, `NativeArray.fss`, `future.tex`) and section 9 (the revival's comment): the team's intent and each way's evidence.
- FACTS F-27, F-18, F-379, F-119 (facts-extract): today's load check for a generic beside a plain declaration, the loader and `double[]`, the native `Int` gone, and the scalar block.
- `explorations/fortress-gap-ledger.md` R-159, R-475 (facts-extract): walk's earlier refusal of generic pairs, now fixed.
- `Library/FortressLibrary.fss` (grep of the factories' `typecase`, `additiveIdentity`, `openRange`): the witness is of the result type.
- `/home/user/fortress/.claude/skills/fortress-repo/references/exploring.md`: what a decision not taken holds, and whose choice it is.
- The entries quoted (F-317, F-159, F-229) settled (a), (b) and (c) nearly whole. P-85 and P-84 were needed for (d) and for (a)'s conclusion.

---

## A4. A program's own concatenation beside `String`'s

**The refusal at load: a true refusal, not a flake.**

- **Why the shell run loaded.** Walk checks a program's operator declarations against the library's only when it analyses the library afresh, on a cold cache. It writes a component to its cache before the check and skips the check on a component it reads back (F-269; R-342). So the refusal shows once and never again on a warm cache. The harness run met the check. My later `bin/fortress` runs read the cached component back and skipped it. "Loaded every run since" is R-342's symptom, not a verdict.
- **Why the refusal is right.** `Rope`'s `opr ||(self, other: Rope)` can meet the library's `opr ||(a: String, b: Any)` at a value that is both a `Rope` and a `String`. Nothing declares that meet and nothing excludes it. F-276 states the rule: under walk, a program's own trait with a functional `||` that can meet `String` needs `excludes { String }` or the meet.
- **Change in the test:** `trait Rope excludes { String } ... end`, the form the suite already uses (`XXXFunctionalMethodMeetOperator.fss`: `trait S excludes { String }`). Then judge the load cold: through the harness, or from an empty private cache, since a test that depends on this check must run from an empty cache (F-269).
- **Report:** no new defect. The refusal is the Meet Rule working. The warm-cache pass is R-342, already recorded. I name R-342 and F-269 in the report as what misled the first reading.

**Assert `("ab" || t).depth = 1`: the expectation is wrong; walk is right.**

- With `t: String = "cd"`, the top-level `opr ||(a: String, b: String)` reaches `FlatString`'s own `||` by `typecase` (F-249; F-276). That gives a `FlatString` of depth 0. Two short flat strings stay flat. Only two long ones make a concatenation node of depth 1. `StringConcatenationFamiliesWalk.fss:19-20` asserts exactly that: "|| of two short flat strings is flat", depth 0, and `alpha || alpha`, depth 1.
- The premise "`||` of two strings builds a `CatString`" is false for short strings. The literal `"ab"` beside the variable `t` is not folded before walk, since F-343 folds only literals, so this is the library's run-time choice.
- **Change in the test:** drop the assertion, since `String`'s depth is not this test's subject and `StringConcatenationFamiliesWalk` already gates it. If kept, it asserts 0, citing F-249.
- **Report:** no defect.

**Assert `"abcdef"[:3:2] = "ac"`: the expectation is right, but the defect is known.**

- The specification treats the implicit range `:b:c` as `l:b:c`, here `0:3:2`, so `ac` is its answer. The library completes it from the axis's right end and gives `bd`. That is R-609, a library bug (`NEGATIVE-VERIFIED`), held by the expected failure `ProjectFortress/tests/XXXSubscriptImplicitStridedRange.fss`, which asserts this very `"abcdef"[:3:2] = "ac"` (F-83).
- **Change in the test:** remove the assertion. It is outside the test's subject, it would make a non-`XXX` test fail, and the `XXX` test already holds the specification's answer. If the test needs a strided subscript, write the left end, `[0:3:2]` (R-609's workaround).
- **Report:** not a new defect. Name R-609 and its `XXX` test, and file no new row (`records.md`: a new gap gets a row, a known one does not).

**What I report, in sum.** Defects: none new; R-342, R-609 and F-249's behaviour named. Decisions: `excludes { String }` over declaring the meet, because the meet would need a body and a `Rope` is never a `String`; and dropping the two assertions as outside the test's subject. Test change: `trait Rope excludes { String }`, the two assertions removed, and the load judged cold. For FACTS: none.

Sources:
- FACTS F-269, F-343 (facts-extract): the check runs only on a cold cache, and literal folding.
- `explorations/fortress-gap-ledger.md` R-342, R-609 (facts-extract): the cache skipping the overload check, and the implicit strided subscript bug with its `XXX` test and workaround.
- `ProjectFortress/tests/StringConcatenationFamiliesWalk.fss:1-30`: the depth of short against long concatenations.
- `ProjectFortress/tests/XXXFunctionalMethodMeetOperator.fss` and `.test`: the suite's `excludes { String }` form for a program's `||`.
- `ProjectFortress/tests/XXXSubscriptImplicitStridedRange.fss`: the expected failure already asserts `"abcdef"[:3:2] = "ac"`.
- `ProjectFortress/tests/` listing: which of these tests exist.
- The entries quoted (F-276, F-249, F-83) settled all three items. The tests and R-342 confirmed the details: the short/long depth rule and the cold-cache rule.
