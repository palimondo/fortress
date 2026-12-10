<!-- Climb batch 40, rung M: the judge's ruling on the skeptic's contested fix c6e938ed7d, the vocabularies' DOT and number-by-array products at arrays without sizes generic in the element type. -->

# Rung M: the judge's ruling

One launch of the judge worked this rung; no earlier JUDGE.md was on the branch (head `99557cd46a`). Nothing was built or run: the ruling reads the specification, the library, the record and the two sides' quoted results.

**Decision: stands.** The one contested fix, `c6e938ed7d`, is upheld; nothing is reverted.

## The contested fix

`c6e938ed7d` makes C4's and the APL program's `DOT` between two arrays without sizes and their number-by-array juxtapositions generic in the element type by the library's bound, `T extends { Number, MultiplicativeRing[\T\] }`, the juxtapositions once per rank (`explorations/run-c4/src/FlatArrays.fsi:59-65`, `FlatArrays.fss:210-218`; `explorations/apl/mg/FlatArrays2.fsi:148-154`, `FlatArrays2.fss:214-222`), where the worker wrote them at `RR64` alone, the juxtapositions over any `I extends Index`.

### The rule

A set of declarations with static parameters is valid when every pair satisfies the Meet Rule: "$d_1$ and $d_2$ exclude each other, or one of them is more specific than the other, or some declaration of the set is more specific than both and applicable to every call to which both are applicable" (`Specification/advanced/overloading.tex:551-553`); more specific means that the other is applicable to every call to which it is, and not the other way round (`:539-541`); each static parameter stands for any type within its bound (`:583-589`).

### The worker's form fails it

- The library's `opr DOT[\T extends { Number, MultiplicativeRing[\T\] }, nat n\](me: Vector[\T,n\], other: Vector[\T,n\]): T` (`Library/FortressLibrary.fsi:1825-1826`) and its number-by-vector and number-by-matrix juxtapositions (`:1828-1842`, `:1947-1963`) are applicable to `Vector[\T,n\]` and `Matrix[\T,n,m\]` at every element type within the bound, `ZZ32` among them (`:579`, `ZZ32` extends `Integral[\ZZ32\]`, which extends `MultiplicativeRing[\I\]`, `:473`; `AnyIntegral extends { Number }`, `:468`).
- The worker's `opr DOT(a: Array[\RR64,ZZ32\], b: Array[\RR64,ZZ32\]): RR64` is applicable to no `Vector[\ZZ32,n\]`, since `Array` is invariant in its element type; the library's is applicable to no subarray. So neither is more specific than the other, and they meet at `(Vector[\RR64,n\], Vector[\RR64,n\])`, where no declaration of the set is more specific than both. The pair is invalid; the juxtapositions at `RR64` beside the library's generic `(other: T, me: Vector[\T,n\])` likewise.
- REPORT.md's claim, "the sized declaration (the library's `DOT` and scalar products at `Vector` and `Matrix`, ...) lies inside the new one and covers the meet" (section "The declarations at unsized types, and those not made"), holds only at `T = RR64`. For the vocabulary's own `view`, `gather` and `outerLt` it holds, as SKEPTIC.md agrees (its item 4).
- The worker's evidence, `typecheck` with rc=0 against the library (Decision 6), cannot show validity: the checker "judges a unit's own name against the implicit library's by the No Duplicates Rule only" (R-918, `explorations/fortress-gap-ledger.md:680`). Inside one component, with the library's declaration copied under another name, the checker refuses the pair, as SKEPTIC.md's finding 1 quotes it from `probes/meet/` with `FORTRESS_LIBRARY=one bin/fortress typecheck SkDotCopy.fss`:

      Invalid overloading of ODOT in component SkDotCopy:
       (Array[\RR64,ZZ32\], Array[\RR64,ZZ32\])->RR64 @ .../SkDotCopy.fss:6:1-67
   and [\T extends Number MultiplicativeRing[\T\], nat n\](Vector[\T,n\], Vector[\T,n\])->T @ .../SkDotCopy.fss:5:1-113

  The worker's own Decision 7 declines `+`, `-` and `×` at unsized types on exactly this ground ("Not taken: declaring them as C4's `×` already is, which would make microGPT's two programs pass the checker on an invalid overloading"); the same reading reaches `DOT` and the scalar products.

### The skeptic's form satisfies it

- `Vector[\T,n\]` extends `Array1[\T,0,n\]` (`FortressLibrary.fsi:1784-1786`), which extends `StandardMutableArrayType[\Array1[\T,b0,s0\],T,ZZ32\]` (`:1760-1762`), which extends `Array[\E,I\]` (`:1692-1693`). So the library's sized declarations are applicable only to calls to which the vocabulary's generic ones are, and are more specific; the Return Type Rule holds at each instance (`T` against `T`; `Vector[\T,n\]` below `Array[\T,ZZ32\]`, `Matrix[\T,n,m\]` below `Array[\T,(ZZ32,ZZ32)\]`).
- Neither side probed the generic forms beside the library's other declarations of these names; read from the library's text, each pair excludes:
  - `MultiplicativeRing[\T\]`'s `opr juxtaposition(self, other: T): T` (`:286`): the number argument pins the trait's parameter to the vocabulary's `T`, and the array argument must then be a `T`, which is a `Number`; every array extends `HasRank` (`:1547-1548`, `:1622`), and `trait HasRank ... excludes { Number, AnyMaybe }` (`:1351`). The worker's reading for `RR64` (REPORT.md, the same section) holds at `T` by this exclusion.
  - The number types' own `DOT` and juxtaposition, as `RR64`'s (`:341`, `:343-344`): excluded at the array position by the same `HasRank`.
  - The string juxtapositions (`:2699-2701`): `String` excludes `Number` (`:2595-2596`), and an `Array[\T,ZZ32\]` that is a `String` would extend `DelegatedIndexed[\T,ZZ32\]` and `DelegatedIndexed[\Char,ZZ32\]`, so `T = Char`, outside the bound (`overloading.tex:583-589`).
  - The matrix and vector-by-matrix products (`:1933-1937`, `:1940-1944`): excluded by the index type, `ZZ32` against `(ZZ32,ZZ32)`.
- One declaration per rank, not `[\T, I extends Index\]`: an index-generic form would be valid by the language, but the compiled checker's positional restriction, "the static parameters of ... should correspond position by position" (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:1059-1062`), refuses it beside the library's `[\T, nat n\]`. The specification states this restriction as the implementation's, not the language's (`overloading.tex:644-653`, row 398). So per rank is the one form that both the rules and today's checker take.
- The precedent in the record: fork M2 gives the vocabulary's `gather` the same bound, "`gather`'s bound `{ Number, MultiplicativeRing[\T\] }`, as the library's `Matrix` asks and C5 writes" (`explorations/coordinator/CLIMB-BATCH-40.md:490`).

### Fork M1's text

Fork M1's way (a) writes `opr DOT(a: Array[\RR64,ZZ32\], b: Array[\RR64,ZZ32\]): RR64` as its example and asks that "the rung tests each new declaration against the library's by the overloading rules (P-45, P-157, P-160)" (`CLIMB-BATCH-40.md:462`). Where the example fails the condition, the condition holds: the example names the operation and the unsized type, which the skeptic's form keeps (the models' arrays are `Array[\RR64,...\]`, an instance of it), with a forwarding body as way (a) asks. The fix stays inside the fork's default and P-87 (the vocabulary is repaired around the model); it changes no model line and is the vocabulary's, so reversible.

### What it changes for microGPT

Nothing that the models run: their values are `RR64`. SKEPTIC.md quotes, on the fix, F-58's command (`probes/f58.sh fix c4 apl`) with the table of step 4 again ('FlatData.fss 2', 'total 2', 'crashes 3' for C4; 'FlatData2.fss 2', 'AplMgSyntax.fsi 1', 'total 3', 'crashes 2' for the APL program, `diff` against step 4's printing nothing), and `explorations/coordinator/tools/mg-run.sh <tree>/tmp/rung-model-vocabularies-checker/skeptic/mg m` giving 'VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS' and 'rc=0' for each of the three programs. The vocabularies are no file of a stage or a track. The record shows no compiled run of the vocabularies on `c6e938ed7d`: SKEPTIC.md's compiled `SkVocabC4C` ran on the worker's code; the section asks the checker only (its step 6).

### The ways that remain

Removing the declarations leaves sites that a valid vocabulary declaration clears, against fork M1's default; meet declarations at `RR64` are refused by the checker's positional rule and by walk at the call (SKEPTIC.md, finding 1). One answer remains, so the point is neither a fork nor an ask.

## Ruling, by side

- **The worker, right:** the sized `view`, `gather` and `outerLt` lie inside their unsized declarations; the number pins `MultiplicativeRing`'s parameter, so the number-by-array forms exclude its juxtaposition. **Wrong:** that the library's generic `DOT` and scalar products lie inside `RR64`-only declarations; that `typecheck` rc=0 against the library tests the pair (R-918).
- **The skeptic, right:** the Meet Rule refuses the `RR64`-only forms (`overloading.tex:551-553`); R-918 is why the checker accepts them against the library; the generic forms are valid beside the library's sized ones; the per-rank split follows from `OverloadingChecker.scala:1059-1062`. Its probes copied the library's sized forms only; the other declarations of the names exclude by the library's text, above.

## Test lines

The ruling restores and keeps no respelled test line: the rung's diff in the test folders, `git diff --stat 206b7614a0..HEAD -- ProjectFortress/tests ProjectFortress/compiler_tests ProjectFortress/one_library_tests explorations/compile-ladder/gate`, prints '9 files changed, 66 insertions(+)', four new tests and one line of `suite-compiled.tsv`, and no deleted line. `c6e938ed7d` touches no test.

## For the curator

Nothing: the point meets one answer by the rules.
