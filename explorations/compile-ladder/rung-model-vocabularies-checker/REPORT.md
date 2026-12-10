<!-- Climb batch 40, rung M: microGPT's three programs under the compiled checker on the one library -- a while clause that binds (R-1401), the index bound in the vocabularies of C4 and of the APL program (PLAN item 61), their own sites, and declarations at the models' unsized types (fork M1's default); no model line changes. -->

# Rung M: the model's programs under the checker

- problem: the planner's probe, C5 one checker crash and C4 41, the APL program 52 sites under F-58's command: `explorations/compile-ladder/plan-40/probes/recheck/notes.md:41-57`
- spec: `Specification/basic/expressions/while.tex:12-38` ("While Loops"); for the declarations not made, `Specification/advanced/overloading.tex:282-311` (the Meet Rule for functions) and `:528-530` (a functional method beside a function)
- precedent: the parser's own empty loop body, `ProjectFortress/src/com/sun/fortress/parser/DelimitedExpr.rats:150-164` (a written `do end` is a `Do` of one empty block); the vocabularies follow the library's sized factories and bounds (`Library/FortressLibrary.fsi:1784`, `:1903`, `:2025`), C5's tabulated diagonal product (`explorations/run-c5/fable/lib/ArrayAlgebra.fss:38`) and C4's own reflect-and-view idiom (`explorations/run-c4/src/FlatArrays.fss:55-64`)
- deviation: `makeWhile(Span, Expr)` builds the block through `makeDo(Span, Option<Type>, List<Expr>)` (`nodes_util/ExprFactory.java:1615-1619`), which writes `atomic` false and `withinDo` true as the parser's `DoFront` does, with no location (`DelimitedExpr.rats:157-163` writes none for a plain `do`); none in the vocabularies beyond the forms the brief's M2 gives, each listed under "Decisions"
- historical: `ProjectFortress/src/com/sun/fortress/nodes_util/ExprFactory.java`

## What changed and why

1. **R-1401.** `ExprFactory.makeWhile(Span, Expr)` (`ProjectFortress/src/com/sun/fortress/nodes_util/ExprFactory.java:1573-1577`), which both desugarings call for `while x <- e do b end` (`compiler/desugarer/PreTypeCheckDesugaringVisitor.java:360`, `PreDisambiguationDesugaringVisitor.java:413`), built the rewritten loop `while __whileCond(e, fn x => b) do end` with a body of no block, beside the team's comment 'Might not work; empty Do may be naughty.'; the checker's `SDo` case (`scala_src/typechecker/impls/Misc.scala:536-549`) reads `fs.last` and crashed. It now builds a `do` of one empty block, as the parser builds a written `do end`. The checker's case stays (fork M2). Commit `d78f3e4b8f`.
2. **The index bound (PLAN item 61) and the ring bound.** `[\I\]` to `[\I extends Index\]` at each generic declaration over an array's index (P-156), and `{ Number, MultiplicativeRing[\T\] }` where an element type reaches the library's `Vector` or `Matrix`. Commit `86ef9bc8c1`.
3. **The vocabularies' own sites** (fork M2). Commit `c55b562091`.
4. **The models' unsized arrays** (fork M1, its default): the declarations at unsized types that the rules allow. Commit `2bf480581b`.
5. **Two expected-failure tests** for defects measured on the way: `ProjectFortress/tests/XXXTopLevelArrayPlusBesideAdditiveGroupWalk` (commit `5e7e6350c6`) and `ProjectFortress/compiler_tests/XXXFunctionExpressionAppliedWhereItStands`.

The finding that shapes step 4: **an operator over two arrays whose types carry no size cannot be declared validly beside `AdditiveGroup`'s `+` and `-` or `MultiplicativeRing`'s `TIMES` and juxtaposition.** One type can extend both an array type without sizes and `AdditiveGroup[\X\]` (no trait of the pair excludes the other), so neither declaration is more specific, they do not exclude, and no declaration covers their meet: the Meet Rule for functions, which judges a function beside a functional method (`advanced/overloading.tex:528-530`), refuses the pair, and a component imports the library's declarations (`basic/components/source-code.tex`, "Import Statements"). Both paths refuse the shape inside one component and accept it across the library (below). So the models' `+`, `-` and `×` between arrays without sizes, and their products of matrices and rank-3 arrays without sizes, stay refused: those sites need the models' arrays sized, decision D's lines (P-87), and are reserved points. The library itself avoids the pair by exclusion: `Vector`, `Matrix` and `Array3` exclude `AnyMultiplicativeRing` (`Library/FortressLibrary.fsi:1786`, `:1905`, `:1975`), and `StandardMin` excludes `HasRank` (`:197-198`).

## R-1401: the test, its failure on the base, its pass

The test: `ProjectFortress/one_library_tests/OneLibraryWhileClauseBinding.fss` and `.test` (`link`, `run`, `run_out_contains=PASS`), the probe's `WhileBindCompiled.fss` asserting its count, `k` = 2, and its rest, `w = "ef"`.

On the base's code (the tree before the edit was first built), 2026-12-10T11:01:41Z:

    echo "Expected failure: the harness reports OneLibraryWhileClauseBinding's link red, its exception 'java.util.NoSuchElementException: last of empty list' ..."
    FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh base ProjectFortress/one_library_tests OneLibraryComponents.test OneLibraryWhileClauseBinding.test
    . link ProjectFortress/one_library_tests/OneLibraryWhileClauseBinding
     UNEXPECTED exception
    java.util.NoSuchElementException: last of empty list
    FAILURES!!!
    Tests run: 16,  Failures: 2,  Errors: 0

After the fix, built (`ant compileAll`, which started both caches again) and the fourteen compiled again by the same call:

    FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh fix ProjectFortress/one_library_tests OneLibraryComponents.test OneLibraryWhileClauseBinding.test
    . link ProjectFortress/one_library_tests/OneLibraryWhileClauseBinding  OK (time = 3129ms)
    . run ProjectFortress/one_library_tests/OneLibraryWhileClauseBinding (2319ms) PASS
    OK (16 tests)

Walk's tests of a `while` clause that binds, on the fix: `tests/GeneratorDeclarations.fss` (`while v <- (if n > 0 then Just ... end)`, `:54`) and `tests/whileTest.fss` (`while (x,y) <- neqOrMaybe(a,i)`, `:36`), both green:

    explorations/compile-ladder/rung-inference-walk/harness-one.sh <tree>/tmp/rung-model-vocabularies-checker/h1 ProjectFortress/tests/GeneratorDeclarations.fss ProjectFortress/tests/whileTest.fss
    OK (2 tests)

The demos `aStar.fss` and `Lambda.fss` also write such a loop; the gather runs the demos. `compiler_tests/XXXWhileGeneratorClause` (R-463, the prelude's missing `__whileCond`) is refused at the disambiguator, before the checker; the compiler track of `ant testQuick` runs it (below).

C5 under F-58's command on `d78f3e4b8f`: `ArrayAlgebra`, `MicroGptData`, `MicroGpt`, `MicroGptQuick` 0 errors each, 'crashes 0', 'total 0' (the planner's probe had the crash '@@TC DECL-CRASH FnDecl .../MicroGptData.fss:20:1-30:4 java.util.NoSuchElementException'). No later commit changes a file that C5's check reads (C5 imports neither vocabulary), so this is C5's count on the final tree.

## Where the fix belongs

- R-1401: the site is the node factory, which the team's comment marks; the parser never writes a `do` of no block (`DelimitedExpr.rats:150-164`: `Do` is one or more `DoFront`). The way not taken: an empty `do` typed `()` in the checker's `SDo` case (fork M2's other way), which would leave the malformed node to every later phase. `makeWhile(Span, Expr)` has the two callers named; no other caller (`grep -rn makeWhile ProjectFortress/src`: the parsers call the three-argument form). No precedent repaired the same defect; the base's `ExprFactory.java` builds a `do` of no block at this one site (`git show 206b7614a0:ProjectFortress/src/com/sun/fortress/nodes_util/ExprFactory.java | grep -c 'Collections.<Block>emptyList()'` prints 1).
- The vocabularies: each repair is in the vocabulary's own file, as the brief places them; the library and C5 are other rungs'.

## The vocabularies: each line before and after

The whole diff, `git diff -U0 206b7614a0 2bf480581b` over the six files, follows; each hunk is a vocabulary line, none a model line.

```diff
--- a/explorations/apl/mg/AplMg.fsi
+++ b/explorations/apl/mg/AplMg.fsi
@@ -19 +19 @@ iota(n: ZZ32): Array[\ZZ32,ZZ32\]
-ravel[\T extends Number, nat r, nat c\](m: Matrix[\T,r,c\]): Array[\T,ZZ32\]
+ravel[\T extends { Number, MultiplicativeRing[\T\] }, nat r, nat c\](m: Matrix[\T,r,c\]): Array[\T,ZZ32\]
@@ -41 +41 @@ cycle[\nat s\](n: ZZ32, v: Vector[\ZZ32,s\]): Array[\ZZ32,ZZ32\]
-opr +[\I\](s: ZZ32, a: Array[\ZZ32,I\]): Array[\ZZ32,I\]
+opr +[\I extends Index\](s: ZZ32, a: Array[\ZZ32,I\]): Array[\ZZ32,I\]
@@ -50,0 +51,4 @@ pow(b: RR64, e: ZZ32): RR64
+(* the causal mask's comparison at the model's keys, whose types carry no
+   size: forwards to the sized one *)
+outerLt(l: Array[\ZZ32,ZZ32\], r: Array[\ZZ32,ZZ32\]): Array[\RR64,(ZZ32,ZZ32)\]
+
--- a/explorations/apl/mg/AplMg.fss
+++ b/explorations/apl/mg/AplMg.fss
@@ -6,0 +7 @@ import FlatArrays2.{...}
+import NatReflect.{...}
@@ -12 +13 @@ iota(n: ZZ32): Array[\ZZ32,ZZ32\] = keys(n, fn (i: ZZ32): ZZ32 => i)
-ravel[\T extends Number, nat r, nat c\](m: Matrix[\T,r,c\]): Array[\T,ZZ32\] = do
+ravel[\T extends { Number, MultiplicativeRing[\T\] }, nat r, nat c\](m: Matrix[\T,r,c\]): Array[\T,ZZ32\] = do
@@ -35 +36 @@ cycle[\nat s\](n: ZZ32, v: Vector[\ZZ32,s\]): Array[\ZZ32,ZZ32\] =
-opr +[\I\](s: ZZ32, a: Array[\ZZ32,I\]): Array[\ZZ32,I\] = a.map[\ZZ32\](fn (e: ZZ32): ZZ32 => s + e)
+opr +[\I extends Index\](s: ZZ32, a: Array[\ZZ32,I\]): Array[\ZZ32,I\] = a.map[\ZZ32\](fn (e: ZZ32): ZZ32 => s + e)
@@ -38,0 +40,3 @@ pow(b: RR64, e: ZZ32): RR64 = b^e
+outerLt(l: Array[\ZZ32,ZZ32\], r: Array[\ZZ32,ZZ32\]): Array[\RR64,(ZZ32,ZZ32)\] = outerLtN(l, r, reflect(|l|), reflect(|r|))
+outerLtN[\nat s, nat k\](l: Array[\ZZ32,ZZ32\], r: Array[\ZZ32,ZZ32\], _: N[\s\], _: N[\k\]): Array[\RR64,(ZZ32,ZZ32)\] =
+    outerLt(VectorView[\ZZ32,s\](l), VectorView[\ZZ32,k\](r))
--- a/explorations/apl/mg/FlatArrays2.fsi
+++ b/explorations/apl/mg/FlatArrays2.fsi
@@ -56 +56 @@ mat(r: ZZ32, c: ZZ32, f: (ZZ32,ZZ32) -> RR64): Array[\RR64,(ZZ32,ZZ32)\]
-opr ×[\T extends Number, nat s\](a: Vector[\T,s\], b: Vector[\T,s\]): Array[\T,ZZ32\]
+opr ×[\T extends { Number, MultiplicativeRing[\T\] }, nat s\](a: Vector[\T,s\], b: Vector[\T,s\]): Array[\T,ZZ32\]
@@ -58 +58 @@ opr ×[\T extends Number, nat s\](a: Vector[\T,s\], b: Vector[\T,s\]): Array[\T,
-opr ×[\T extends Number, nat n, nat d\](a: Matrix[\T,n,d\], b: Matrix[\T,n,d\]): Array[\T,(ZZ32,ZZ32)\]
+opr ×[\T extends { Number, MultiplicativeRing[\T\] }, nat n, nat d\](a: Matrix[\T,n,d\], b: Matrix[\T,n,d\]): Array[\T,(ZZ32,ZZ32)\]
@@ -60 +60 @@ opr ×[\T extends Number, nat n, nat d\](a: Matrix[\T,n,d\], b: Matrix[\T,n,d\])
-opr ×[\T extends Number, nat p, nat n, nat d\](a: Array3[\T,0,p,0,n,0,d\], b: Array3[\T,0,p,0,n,0,d\]): Array[\T,(ZZ32,ZZ32,ZZ32)\]
+opr ×[\T extends { Number, MultiplicativeRing[\T\] }, nat p, nat n, nat d\](a: Array3[\T,0,p,0,n,0,d\], b: Array3[\T,0,p,0,n,0,d\]): Array[\T,(ZZ32,ZZ32,ZZ32)\]
@@ -62 +62 @@ opr ×[\T extends Number, nat p, nat n, nat d\](a: Array3[\T,0,p,0,n,0,d\], b: A
-opr /[\T extends Number, nat s\](a: Vector[\T,s\], b: Vector[\T,s\]): Array[\T,ZZ32\]
+opr /[\nat s\](a: Vector[\RR64,s\], b: Vector[\RR64,s\]): Array[\RR64,ZZ32\]
@@ -64 +64 @@ opr /[\T extends Number, nat s\](a: Vector[\T,s\], b: Vector[\T,s\]): Array[\T,Z
-opr /[\T extends Number, nat n, nat d\](a: Matrix[\T,n,d\], b: Matrix[\T,n,d\]): Array[\T,(ZZ32,ZZ32)\]
+opr /[\nat n, nat d\](a: Matrix[\RR64,n,d\], b: Matrix[\RR64,n,d\]): Array[\RR64,(ZZ32,ZZ32)\]
@@ -66 +66 @@ opr /[\T extends Number, nat n, nat d\](a: Matrix[\T,n,d\], b: Matrix[\T,n,d\]):
-opr /[\T extends Number, nat p, nat n, nat d\](a: Array3[\T,0,p,0,n,0,d\], b: Array3[\T,0,p,0,n,0,d\]): Array[\T,(ZZ32,ZZ32,ZZ32)\]
+opr /[\nat p, nat n, nat d\](a: Array3[\RR64,0,p,0,n,0,d\], b: Array3[\RR64,0,p,0,n,0,d\]): Array[\RR64,(ZZ32,ZZ32,ZZ32)\]
@@ -68 +68 @@ opr /[\T extends Number, nat p, nat n, nat d\](a: Array3[\T,0,p,0,n,0,d\], b: Ar
-opr /[\T extends Number, I\](a: Array[\T,I\], s: T): Array[\T,I\]
+opr /[\I extends Index\](a: Array[\RR64,I\], s: RR64): Array[\RR64,I\]
@@ -70,4 +70,4 @@ opr /[\T extends Number, I\](a: Array[\T,I\], s: T): Array[\T,I\]
-opr >[\T extends Number, I\](a: Array[\T,I\], s: T): Array[\RR64,I\]
-opr SQRT[\T extends Number, I\](a: Array[\T,I\]): Array[\RR64,I\]
-exp[\T extends Number, I\](a: Array[\T,I\]): Array[\RR64,I\]
-log[\T extends Number, I\](a: Array[\T,I\]): Array[\RR64,I\]
+opr >[\T extends { Number, StandardPartialOrder[\T\] }, I extends Index\](a: Array[\T,I\], s: T): Array[\RR64,I\]
+opr SQRT[\I extends Index\](a: Array[\RR64,I\]): Array[\RR64,I\]
+exp[\I extends Index\](a: Array[\RR64,I\]): Array[\RR64,I\]
+log[\I extends Index\](a: Array[\RR64,I\]): Array[\RR64,I\]
@@ -126 +126 @@ opr +[\nat p, nat n, nat d\](m: Matrix[\RR64,n,d\], t: Array3[\RR64,0,p,0,n,0,d\
-rows[\I\](f: Array[\RR64,ZZ32\] -> Array[\RR64,ZZ32\], a: Array[\RR64,I\]): Array[\RR64,I\]
+rows[\I extends Index\](f: Array[\RR64,ZZ32\] -> Array[\RR64,ZZ32\], a: Array[\RR64,I\]): Array[\RR64,I\]
@@ -142,0 +143,9 @@ flat(ms: Array[\RR64,(ZZ32,ZZ32)\]...): Array[\RR64,ZZ32\]
+(* ------------------------------------- arrays without sizes in their types
+   The model's arrays carry no size in their types: the operations that it
+   applies to them, at those types, each forwarding to the sized one; and the
+   view of such an array at its size, which AplMg's forwarding uses too. *)
+object VectorView[\T extends { Number, MultiplicativeRing[\T\] }, nat n\](base: Array[\T,ZZ32\]) extends Vector[\T,n\] end
+opr DOT(a: Array[\RR64,ZZ32\], b: Array[\RR64,ZZ32\]): RR64
+opr juxtaposition[\I extends Index\](s: RR64, a: Array[\RR64,I\]): Array[\RR64,I\]
+opr juxtaposition[\I extends Index\](a: Array[\RR64,I\], s: RR64): Array[\RR64,I\]
+
--- a/explorations/apl/mg/FlatArrays2.fss
+++ b/explorations/apl/mg/FlatArrays2.fss
@@ -23 +23 @@ mat(r: ZZ32, c: ZZ32, f: (ZZ32,ZZ32) -> RR64): Array[\RR64,(ZZ32,ZZ32)\] = array
-opr ×[\T extends Number, nat s\](a: Vector[\T,s\], b: Vector[\T,s\]): Array[\T,ZZ32\] = a.ivmap[\T\](fn (i, e) => e b[i])
+opr ×[\T extends { Number, MultiplicativeRing[\T\] }, nat s\](a: Vector[\T,s\], b: Vector[\T,s\]): Array[\T,ZZ32\] = a.ivmap[\T\](fn (i, e) => e b[i])
@@ -25 +25 @@ opr ×[\T extends Number, nat s\](a: Vector[\T,s\], b: Vector[\T,s\]): Array[\T,
-opr ×[\T extends Number, nat n, nat d\](a: Matrix[\T,n,d\], b: Matrix[\T,n,d\]): Array[\T,(ZZ32,ZZ32)\] = a.ivmap[\T\](fn (i, e) => e b[i])
+opr ×[\T extends { Number, MultiplicativeRing[\T\] }, nat n, nat d\](a: Matrix[\T,n,d\], b: Matrix[\T,n,d\]): Array[\T,(ZZ32,ZZ32)\] = a.ivmap[\T\](fn (i, e) => e b[i])
@@ -27 +27 @@ opr ×[\T extends Number, nat n, nat d\](a: Matrix[\T,n,d\], b: Matrix[\T,n,d\])
-opr ×[\T extends Number, nat p, nat n, nat d\](a: Array3[\T,0,p,0,n,0,d\], b: Array3[\T,0,p,0,n,0,d\]): Array[\T,(ZZ32,ZZ32,ZZ32)\] = a.ivmap[\T\](fn (i, e) => e b[i])
+opr ×[\T extends { Number, MultiplicativeRing[\T\] }, nat p, nat n, nat d\](a: Array3[\T,0,p,0,n,0,d\], b: Array3[\T,0,p,0,n,0,d\]): Array[\T,(ZZ32,ZZ32,ZZ32)\] = a.ivmap[\T\](fn (i, e) => e b[i])
@@ -29 +29 @@ opr ×[\T extends Number, nat p, nat n, nat d\](a: Array3[\T,0,p,0,n,0,d\], b: A
-opr /[\T extends Number, nat s\](a: Vector[\T,s\], b: Vector[\T,s\]): Array[\T,ZZ32\] = a.ivmap[\T\](fn (i, e) => e / b[i])
+opr /[\nat s\](a: Vector[\RR64,s\], b: Vector[\RR64,s\]): Array[\RR64,ZZ32\] = a.ivmap[\RR64\](fn (i, e) => e / b[i])
@@ -31 +31 @@ opr /[\T extends Number, nat s\](a: Vector[\T,s\], b: Vector[\T,s\]): Array[\T,Z
-opr /[\T extends Number, nat n, nat d\](a: Matrix[\T,n,d\], b: Matrix[\T,n,d\]): Array[\T,(ZZ32,ZZ32)\] = a.ivmap[\T\](fn (i, e) => e / b[i])
+opr /[\nat n, nat d\](a: Matrix[\RR64,n,d\], b: Matrix[\RR64,n,d\]): Array[\RR64,(ZZ32,ZZ32)\] = a.ivmap[\RR64\](fn (i, e) => e / b[i])
@@ -33 +33 @@ opr /[\T extends Number, nat n, nat d\](a: Matrix[\T,n,d\], b: Matrix[\T,n,d\]):
-opr /[\T extends Number, nat p, nat n, nat d\](a: Array3[\T,0,p,0,n,0,d\], b: Array3[\T,0,p,0,n,0,d\]): Array[\T,(ZZ32,ZZ32,ZZ32)\] = a.ivmap[\T\](fn (i, e) => e / b[i])
+opr /[\nat p, nat n, nat d\](a: Array3[\RR64,0,p,0,n,0,d\], b: Array3[\RR64,0,p,0,n,0,d\]): Array[\RR64,(ZZ32,ZZ32,ZZ32)\] = a.ivmap[\RR64\](fn (i, e) => e / b[i])
@@ -35,5 +35,5 @@ opr /[\T extends Number, nat p, nat n, nat d\](a: Array3[\T,0,p,0,n,0,d\], b: Ar
-opr /[\T extends Number, I\](a: Array[\T,I\], s: T): Array[\T,I\] = a.map[\T\](fn (e) => e / s)
-opr >[\T extends Number, I\](a: Array[\T,I\], s: T): Array[\RR64,I\] = a.map[\RR64\](fn (e) => if e > s then 1.0 else 0.0 end)
-opr SQRT[\T extends Number, I\](a: Array[\T,I\]): Array[\RR64,I\] = a.map[\RR64\](fn (e) => SQRT e)
-exp[\T extends Number, I\](a: Array[\T,I\]): Array[\RR64,I\] = a.map[\RR64\](exp)
-log[\T extends Number, I\](a: Array[\T,I\]): Array[\RR64,I\] = a.map[\RR64\](log)
+opr /[\I extends Index\](a: Array[\RR64,I\], s: RR64): Array[\RR64,I\] = a.map[\RR64\](fn (e) => e / s)
+opr >[\T extends { Number, StandardPartialOrder[\T\] }, I extends Index\](a: Array[\T,I\], s: T): Array[\RR64,I\] = a.map[\RR64\](fn (e) => if e > s then 1.0 else 0.0 end)
+opr SQRT[\I extends Index\](a: Array[\RR64,I\]): Array[\RR64,I\] = a.map[\RR64\](fn (e) => SQRT e)
+exp[\I extends Index\](a: Array[\RR64,I\]): Array[\RR64,I\] = a.map[\RR64\](exp)
+log[\I extends Index\](a: Array[\RR64,I\]): Array[\RR64,I\] = a.map[\RR64\](log)
@@ -50 +50 @@ object Diag[\nat s\](d: Vector[\RR64,s\]) extends Matrix[\RR64,s,s\]
-        other.ivmap[\RR64\](fn (ij: (ZZ32,ZZ32), e: RR64): RR64 => do (i, j) = ij; d[i] e end)
+        matrix[\RR64,s,s2\]().tabulate(fn (i: ZZ32, j: ZZ32): RR64 => d[i] other[i,j])
@@ -84 +84,2 @@ heads(base: Array[\RR64,(ZZ32,ZZ32)\], p: ZZ32, nh: ZZ32, k: ZZ32): Array[\RR64,
-    (nr, nc) = base.sizes
+    (r1, c1) = base.bounds.upper
+    (nr, nc) = (r1 + 1, c1 + 1)
@@ -96 +97,2 @@ unheads(t: Array[\RR64,(ZZ32,ZZ32,ZZ32)\], nh: ZZ32): Array[\RR64,(ZZ32,ZZ32)\]
-    (np, p, k) = t.sizes
+    (q1, p1, k1) = t.bounds.upper
+    (np, p, k) = (q1 + 1, p1 + 1, k1 + 1)
@@ -107 +109,2 @@ plane(t: Array[\RR64,(ZZ32,ZZ32,ZZ32)\], p: ZZ32): Array[\RR64,(ZZ32,ZZ32)\] = d
-    (np, b, c) = t.sizes
+    (q1, b1, c1) = t.bounds.upper
+    (np, b, c) = (q1 + 1, b1 + 1, c1 + 1)
@@ -116,2 +119,2 @@ opr juxtaposition[\nat p, nat n, nat d, nat m\](x: Array3[\RR64,0,p,0,n,0,d\], y
-    out = array[\RR64\](np, xn, yd)
-    for q <- 0#np do (plane(out, q)).assign((plane(x, q)) (plane(y, q))) end
+    out = array3[\RR64,p,n,m\]()
+    for q <- 0#np do (PlaneView[\n,m\](out, q))[:] := (PlaneView[\n,d\](x, q)) (PlaneView[\d,m\](y, q)) end
@@ -128 +131 @@ opr +[\nat p, nat n, nat d\](m: Matrix[\RR64,n,d\], t: Array3[\RR64,0,p,0,n,0,d\
-object RowView[\nat r, nat c\](base: Matrix[\RR64,r,c\], i: ZZ32) extends Vector[\RR64,c\]
+object RowView[\nat c\](base: Array[\RR64,(ZZ32,ZZ32)\], i: ZZ32) extends Vector[\RR64,c\]
@@ -134 +137,5 @@ end
-row[\nat r, nat c\](m: Matrix[\RR64,r,c\], i: ZZ32): Array[\RR64,ZZ32\] = RowView[\r,c\](m, i)
+rowN[\nat c\](m: Array[\RR64,(ZZ32,ZZ32)\], i: ZZ32, _: N[\c\]): Vector[\RR64,c\] = RowView[\c\](m, i)
+row(m: Array[\RR64,(ZZ32,ZZ32)\], i: ZZ32): Array[\RR64,ZZ32\] = do
+    (r1, c1) = m.bounds.upper
+    rowN(m, i, reflect(c1 + 1))
+  end
@@ -136 +143 @@ row[\nat r, nat c\](m: Matrix[\RR64,r,c\], i: ZZ32): Array[\RR64,ZZ32\] = RowVie
-rows[\I\](f: Array[\RR64,ZZ32\] -> Array[\RR64,ZZ32\], a: Array[\RR64,I\]): Array[\RR64,I\] =
+rows[\I extends Index\](f: Array[\RR64,ZZ32\] -> Array[\RR64,ZZ32\], a: Array[\RR64,I\]): Array[\RR64,I\] =
@@ -138,2 +145,3 @@ rows[\I\](f: Array[\RR64,ZZ32\] -> Array[\RR64,ZZ32\], a: Array[\RR64,I\]): Arra
-        AnyMatrix => do
-            (n, d) = a.sizes
+        m: Array[\RR64,(ZZ32,ZZ32)\] => do
+            (r1, c1) = m.bounds.upper
+            (n, d) = (r1 + 1, c1 + 1)
@@ -141,2 +149,2 @@ rows[\I\](f: Array[\RR64,ZZ32\] -> Array[\RR64,ZZ32\], a: Array[\RR64,I\]): Arra
-            for i <- 0#n do (row(out, i)).assign(f(row(a, i))) end
-            out
+            for i <- 0#n do (row(out, i))[:] := f(row(m, i)) end
+            cast[\Array[\RR64,I\]\](out)
@@ -144,2 +152,3 @@ rows[\I\](f: Array[\RR64,ZZ32\] -> Array[\RR64,ZZ32\], a: Array[\RR64,I\]): Arra
-        else => do
-            (np, n, d) = a.sizes
+        t: Array[\RR64,(ZZ32,ZZ32,ZZ32)\] => do
+            (q1, r1, c1) = t.bounds.upper
+            (np, n, d) = (q1 + 1, r1 + 1, c1 + 1)
@@ -148,2 +157,2 @@ rows[\I\](f: Array[\RR64,ZZ32\] -> Array[\RR64,ZZ32\], a: Array[\RR64,I\]): Arra
-                (po, pa) = (plane(out, q), plane(a, q))
-                for i <- 0#n do (row(po, i)).assign(f(row(pa, i))) end
+                (po, pa) = (plane(out, q), plane(t, q))
+                for i <- 0#n do (row(po, i))[:] := f(row(pa, i)) end
@@ -151 +160 @@ rows[\I\](f: Array[\RR64,ZZ32\] -> Array[\RR64,ZZ32\], a: Array[\RR64,I\]): Arra
-            out
+            cast[\Array[\RR64,I\]\](out)
@@ -159 +168 @@ rows[\nat n, nat d\](f: (Array[\RR64,ZZ32\], Array[\RR64,ZZ32\]) -> Array[\RR64,
-    for i <- 0#nr do (row(out, i)).assign(f(row(x, i), row(y, i))) end
+    for i <- 0#nr do (row(out, i))[:] := f(row(x, i), row(y, i)) end
@@ -167 +176 @@ rows[\nat p, nat n, nat d\](f: (Array[\RR64,ZZ32\], Array[\RR64,ZZ32\]) -> Array
-        for i <- 0#nr do (row(po, i)).assign(f(row(px, i), row(py, i))) end
+        for i <- 0#nr do (row(po, i))[:] := f(row(px, i), row(py, i)) end
@@ -174 +183,2 @@ gather[\T extends Number\](m: Array[\T,(ZZ32,ZZ32)\], ks: Array[\ZZ32,ZZ32\]): A
-    (nr, nc) = m.sizes
+    (r1, c1) = m.bounds.upper
+    (nr, nc) = (r1 + 1, c1 + 1)
@@ -186 +196,2 @@ flat(ms: Array[\RR64,(ZZ32,ZZ32)\]...): Array[\RR64,ZZ32\] = do
-        (nr, nc) = m.sizes
+        (r1, c1) = m.bounds.upper
+        (nr, nc) = (r1 + 1, c1 + 1)
@@ -191,0 +203,16 @@ flat(ms: Array[\RR64,(ZZ32,ZZ32)\]...): Array[\RR64,ZZ32\] = do
+
+(* --------------------------------------- arrays without sizes in their types *)
+(* An array whose run-time type is sized takes the sized declaration, which is
+   more specific; these bodies see the array at its size through a view and
+   forward to the sized declaration. *)
+object VectorView[\T extends { Number, MultiplicativeRing[\T\] }, nat n\](base: Array[\T,ZZ32\]) extends Vector[\T,n\]
+    get(j: ZZ32): T = base.get(j)
+    put(j: ZZ32, x: T): () = base.put(j, x)
+    init0(j: ZZ32, x: T): () = base.init0(j, x)
+    replica[\U\](): Array1[\U,0,n\] = array1[\U,n\]()
+end
+opr DOT(a: Array[\RR64,ZZ32\], b: Array[\RR64,ZZ32\]): RR64 = dotN(a, b, reflect(|a|))
+dotN[\nat n\](a: Array[\RR64,ZZ32\], b: Array[\RR64,ZZ32\], _: N[\n\]): RR64 =
+    (VectorView[\RR64,n\](a)) DOT (VectorView[\RR64,n\](b))
+opr juxtaposition[\I extends Index\](s: RR64, a: Array[\RR64,I\]): Array[\RR64,I\] = a.map[\RR64\](fn (e: RR64): RR64 => s e)
+opr juxtaposition[\I extends Index\](a: Array[\RR64,I\], s: RR64): Array[\RR64,I\] = a.map[\RR64\](fn (e: RR64): RR64 => e s)
--- a/explorations/run-c4/src/FlatArrays.fsi
+++ b/explorations/run-c4/src/FlatArrays.fsi
@@ -15,7 +15,7 @@ mat(r: ZZ32, c: ZZ32, f: (ZZ32,ZZ32) -> RR64): Array[\RR64,(ZZ32,ZZ32)\]
-opr ×[\I\](a: Array[\RR64,I\], b: Array[\RR64,I\]): Array[\RR64,I\]
-opr /[\I\](a: Array[\RR64,I\], b: Array[\RR64,I\]): Array[\RR64,I\]
-opr /[\I\](a: Array[\RR64,I\], s: RR64): Array[\RR64,I\]
-opr >[\I\](a: Array[\RR64,I\], s: RR64): Array[\RR64,I\]
-opr SQRT[\I\](a: Array[\RR64,I\]): Array[\RR64,I\]
-exp[\I\](a: Array[\RR64,I\]): Array[\RR64,I\]
-log[\I\](a: Array[\RR64,I\]): Array[\RR64,I\]
+opr ×[\I extends Index\](a: Array[\RR64,I\], b: Array[\RR64,I\]): Array[\RR64,I\]
+opr /[\I extends Index\](a: Array[\RR64,I\], b: Array[\RR64,I\]): Array[\RR64,I\]
+opr /[\I extends Index\](a: Array[\RR64,I\], s: RR64): Array[\RR64,I\]
+opr >[\I extends Index\](a: Array[\RR64,I\], s: RR64): Array[\RR64,I\]
+opr SQRT[\I extends Index\](a: Array[\RR64,I\]): Array[\RR64,I\]
+exp[\I extends Index\](a: Array[\RR64,I\]): Array[\RR64,I\]
+log[\I extends Index\](a: Array[\RR64,I\]): Array[\RR64,I\]
@@ -39 +39 @@ unheads[\nat a, nat b, nat c\](t: Array3[\RR64,0,a,0,b,0,c\], nh: ZZ32): Array[\
-plane[\nat a, nat b, nat c\](t: Array3[\RR64,0,a,0,b,0,c\], p: ZZ32): Array[\RR64,(ZZ32,ZZ32)\]
+plane[\nat a, nat b, nat c\](t: Array3[\RR64,0,a,0,b,0,c\], p: ZZ32): Matrix[\RR64,b,c\]
@@ -42 +42 @@ plane[\nat a, nat b, nat c\](t: Array3[\RR64,0,a,0,b,0,c\], p: ZZ32): Array[\RR6
-opr juxtaposition[\nat a, nat b, nat c, nat a2, nat b2, nat c2\](x: Array3[\RR64,0,a,0,b,0,c\], y: Array3[\RR64,0,a2,0,b2,0,c2\]): Array[\RR64,(ZZ32,ZZ32,ZZ32)\]
+opr juxtaposition[\nat a, nat b, nat c, nat e\](x: Array3[\RR64,0,a,0,b,0,c\], y: Array3[\RR64,0,a,0,c,0,e\]): Array[\RR64,(ZZ32,ZZ32,ZZ32)\]
@@ -52 +52 @@ rows[\nat a, nat b, nat c, nat a2, nat b2, nat c2\](f: (Array[\RR64,ZZ32\], Arra
-gather[\T extends Number, nat r, nat c, nat k\](m: Matrix[\T,r,c\], ks: Vector[\ZZ32,k\]): Array[\T,(ZZ32,ZZ32)\]
+gather[\T extends { Number, MultiplicativeRing[\T\] }, nat r, nat c, nat k\](m: Matrix[\T,r,c\], ks: Vector[\ZZ32,k\]): Array[\T,(ZZ32,ZZ32)\]
@@ -56,0 +57,8 @@ flat(ms: Array[\RR64,(ZZ32,ZZ32)\]...): Array[\RR64,ZZ32\]
+(* the model's arrays carry no size in their types: the operations that it
+   applies to them, at those types; each forwards to the sized one *)
+opr DOT(a: Array[\RR64,ZZ32\], b: Array[\RR64,ZZ32\]): RR64
+opr juxtaposition[\I extends Index\](s: RR64, a: Array[\RR64,I\]): Array[\RR64,I\]
+opr juxtaposition[\I extends Index\](a: Array[\RR64,I\], s: RR64): Array[\RR64,I\]
+view(p: Array[\RR64,ZZ32\], off: ZZ32, nr: ZZ32, nc: ZZ32): Array[\RR64,(ZZ32,ZZ32)\]
+gather[\T extends { Number, MultiplicativeRing[\T\] }\](m: Array[\T,(ZZ32,ZZ32)\], ks: Array[\ZZ32,ZZ32\]): Array[\T,(ZZ32,ZZ32)\]
+
--- a/explorations/run-c4/src/FlatArrays.fss
+++ b/explorations/run-c4/src/FlatArrays.fss
@@ -25,3 +25,3 @@ mat(r: ZZ32, c: ZZ32, f: (ZZ32,ZZ32) -> RR64): Array[\RR64,(ZZ32,ZZ32)\] = array
-opr ×[\I\](a: Array[\RR64,I\], b: Array[\RR64,I\]): Array[\RR64,I\] = a.ivmap[\RR64\](fn (i: I, e: RR64): RR64 => e b[i])
-opr /[\I\](a: Array[\RR64,I\], b: Array[\RR64,I\]): Array[\RR64,I\] = a.ivmap[\RR64\](fn (i: I, e: RR64): RR64 => e / b[i])
-opr /[\I\](a: Array[\RR64,I\], s: RR64): Array[\RR64,I\] = a.map[\RR64\](fn (e: RR64): RR64 => e / s)
+opr ×[\I extends Index\](a: Array[\RR64,I\], b: Array[\RR64,I\]): Array[\RR64,I\] = a.ivmap[\RR64\](fn (i: I, e: RR64): RR64 => e b[i])
+opr /[\I extends Index\](a: Array[\RR64,I\], b: Array[\RR64,I\]): Array[\RR64,I\] = a.ivmap[\RR64\](fn (i: I, e: RR64): RR64 => e / b[i])
+opr /[\I extends Index\](a: Array[\RR64,I\], s: RR64): Array[\RR64,I\] = a.map[\RR64\](fn (e: RR64): RR64 => e / s)
@@ -29,4 +29,4 @@ opr /[\I\](a: Array[\RR64,I\], s: RR64): Array[\RR64,I\] = a.map[\RR64\](fn (e:
-opr >[\I\](a: Array[\RR64,I\], s: RR64): Array[\RR64,I\] = a.map[\RR64\](fn (e: RR64): RR64 => if e > s then 1.0 else 0.0 end)
-opr SQRT[\I\](a: Array[\RR64,I\]): Array[\RR64,I\] = a.map[\RR64\](fn (e: RR64): RR64 => SQRT e)
-exp[\I\](a: Array[\RR64,I\]): Array[\RR64,I\] = a.map[\RR64\](fn (e: RR64): RR64 => exp(e))
-log[\I\](a: Array[\RR64,I\]): Array[\RR64,I\] = a.map[\RR64\](fn (e: RR64): RR64 => log(e))
+opr >[\I extends Index\](a: Array[\RR64,I\], s: RR64): Array[\RR64,I\] = a.map[\RR64\](fn (e: RR64): RR64 => if e > s then 1.0 else 0.0 end)
+opr SQRT[\I extends Index\](a: Array[\RR64,I\]): Array[\RR64,I\] = a.map[\RR64\](fn (e: RR64): RR64 => SQRT e)
+exp[\I extends Index\](a: Array[\RR64,I\]): Array[\RR64,I\] = a.map[\RR64\](fn (e: RR64): RR64 => exp(e))
+log[\I extends Index\](a: Array[\RR64,I\]): Array[\RR64,I\] = a.map[\RR64\](fn (e: RR64): RR64 => log(e))
@@ -42 +42 @@ object Diag[\nat s\](d: Vector[\RR64,s\]) extends Matrix[\RR64,s,s\]
-        other.ivmap[\RR64\](fn (ij: (ZZ32,ZZ32), e: RR64): RR64 => do (i, j) = ij; d[i] e end)
+        matrix[\RR64,s,s2\]().tabulate(fn (i: ZZ32, j: ZZ32): RR64 => d[i] other[i,j])
@@ -117 +117 @@ end
-plane[\nat a, nat b, nat c\](t: Array3[\RR64,0,a,0,b,0,c\], p: ZZ32): Array[\RR64,(ZZ32,ZZ32)\] = PlaneView[\a,b,c\](t, p)
+plane[\nat a, nat b, nat c\](t: Array3[\RR64,0,a,0,b,0,c\], p: ZZ32): Matrix[\RR64,b,c\] = PlaneView[\a,b,c\](t, p)
@@ -127 +127 @@ end
-opr juxtaposition[\nat a, nat b, nat c, nat a2, nat b2, nat c2\](x: Array3[\RR64,0,a,0,b,0,c\], y: Array3[\RR64,0,a2,0,b2,0,c2\]): Array[\RR64,(ZZ32,ZZ32,ZZ32)\] = do
+opr juxtaposition[\nat a, nat b, nat c, nat e\](x: Array3[\RR64,0,a,0,b,0,c\], y: Array3[\RR64,0,a,0,c,0,e\]): Array[\RR64,(ZZ32,ZZ32,ZZ32)\] = do
@@ -130,2 +130,2 @@ opr juxtaposition[\nat a, nat b, nat c, nat a2, nat b2, nat c2\](x: Array3[\RR64
-    out = array[\RR64\](np, n, yd)
-    for p <- 0#np do (plane(out, p)).assign((plane(x, p)) (plane(y, p))) end
+    out = array3[\RR64,a,b,e\]()
+    for p <- 0#np do (plane(out, p))[:] := (plane(x, p)) (plane(y, p)) end
@@ -144,2 +144,2 @@ rows[\nat r, nat c\](f: Array[\RR64,ZZ32\] -> Array[\RR64,ZZ32\], m: Matrix[\RR6
-    out = array[\RR64\](n, d)
-    for i <- 0#n do (row(out, i)).assign(f(row(m, i))) end
+    out = matrix[\RR64,r,c\]()
+    for i <- 0#n do (row(out, i))[:] := f(row(m, i)) end
@@ -150,2 +150,2 @@ rows[\nat r, nat c, nat r2, nat c2\](f: (Array[\RR64,ZZ32\], Array[\RR64,ZZ32\])
-    out = array[\RR64\](n, d)
-    for i <- 0#n do (row(out, i)).assign(f(row(x, i), row(y, i))) end
+    out = matrix[\RR64,r,c\]()
+    for i <- 0#n do (row(out, i))[:] := f(row(x, i), row(y, i)) end
@@ -156,2 +156,2 @@ rows[\nat a, nat b, nat c\](f: Array[\RR64,ZZ32\] -> Array[\RR64,ZZ32\], t: Arra
-    out = array[\RR64\](np, n, d)
-    for p <- 0#np, i <- 0#n do (row3(out, p, i)).assign(f(row3(t, p, i))) end
+    out = array3[\RR64,a,b,c\]()
+    for p <- 0#np, i <- 0#n do (row3(out, p, i))[:] := f(row3(t, p, i)) end
@@ -162,2 +162,2 @@ rows[\nat a, nat b, nat c, nat a2, nat b2, nat c2\](f: (Array[\RR64,ZZ32\], Arra
-    out = array[\RR64\](np, n, d)
-    for p <- 0#np, i <- 0#n do (row3(out, p, i)).assign(f(row3(x, p, i), row3(y, p, i))) end
+    out = array3[\RR64,a,b,c\]()
+    for p <- 0#np, i <- 0#n do (row3(out, p, i))[:] := f(row3(x, p, i), row3(y, p, i)) end
@@ -169 +169 @@ rows[\nat a, nat b, nat c, nat a2, nat b2, nat c2\](f: (Array[\RR64,ZZ32\], Arra
-gather[\T extends Number, nat r, nat c, nat k\](m: Matrix[\T,r,c\], ks: Vector[\ZZ32,k\]): Array[\T,(ZZ32,ZZ32)\] = do
+gather[\T extends { Number, MultiplicativeRing[\T\] }, nat r, nat c, nat k\](m: Matrix[\T,r,c\], ks: Vector[\ZZ32,k\]): Array[\T,(ZZ32,ZZ32)\] = do
@@ -184 +184,2 @@ flat(ms: Array[\RR64,(ZZ32,ZZ32)\]...): Array[\RR64,ZZ32\] = do
-        (nr, nc) = m.sizes
+        (r1, c1) = m.bounds.upper
+        (nr, nc) = (r1 + 1, c1 + 1)
@@ -189,0 +191,33 @@ flat(ms: Array[\RR64,(ZZ32,ZZ32)\]...): Array[\RR64,ZZ32\] = do
+
+(* --------------------------------------- arrays without sizes in their types *)
+(* The model's arrays carry no size in their types (the constructors above
+   answer Array[\RR64,ZZ32\] and Array[\RR64,(ZZ32,ZZ32)\]); these take them
+   at those types.  An array whose run-time type is sized takes the sized
+   declaration, which is more specific; these bodies see the array at its size
+   through a view and forward to the sized declaration. *)
+object VectorView[\T extends { Number, MultiplicativeRing[\T\] }, nat n\](base: Array[\T,ZZ32\]) extends Vector[\T,n\]
+    get(j: ZZ32): T = base.get(j)
+    put(j: ZZ32, x: T): () = base.put(j, x)
+    init0(j: ZZ32, x: T): () = base.init0(j, x)
+    replica[\U\](): Array1[\U,0,n\] = array1[\U,n\]()
+end
+object MatrixView[\T extends { Number, MultiplicativeRing[\T\] }, nat r, nat c\](base: Array[\T,(ZZ32,ZZ32)\]) extends Matrix[\T,r,c\]
+    get(ij: (ZZ32,ZZ32)): T = base.get(ij)
+    put(ij: (ZZ32,ZZ32), x: T): () = base.put(ij, x)
+    init0(ij: (ZZ32,ZZ32), x: T): () = base.init0(ij, x)
+    replica[\U\](): Array2[\U,0,r,0,c\] = array2[\U,r,c\]()
+end
+opr DOT(a: Array[\RR64,ZZ32\], b: Array[\RR64,ZZ32\]): RR64 = dotN(a, b, reflect(|a|))
+dotN[\nat n\](a: Array[\RR64,ZZ32\], b: Array[\RR64,ZZ32\], _: N[\n\]): RR64 =
+    (VectorView[\RR64,n\](a)) DOT (VectorView[\RR64,n\](b))
+opr juxtaposition[\I extends Index\](s: RR64, a: Array[\RR64,I\]): Array[\RR64,I\] = a.map[\RR64\](fn (e: RR64): RR64 => s e)
+opr juxtaposition[\I extends Index\](a: Array[\RR64,I\], s: RR64): Array[\RR64,I\] = a.map[\RR64\](fn (e: RR64): RR64 => e s)
+view(p: Array[\RR64,ZZ32\], off: ZZ32, nr: ZZ32, nc: ZZ32): Array[\RR64,(ZZ32,ZZ32)\] = viewU(p, off, nr, nc, reflect(|p|))
+viewU[\nat s\](p: Array[\RR64,ZZ32\], off: ZZ32, nr: ZZ32, nc: ZZ32, _: N[\s\]): Array[\RR64,(ZZ32,ZZ32)\] =
+    view(VectorView[\RR64,s\](p), off, nr, nc)
+gather[\T extends { Number, MultiplicativeRing[\T\] }\](m: Array[\T,(ZZ32,ZZ32)\], ks: Array[\ZZ32,ZZ32\]): Array[\T,(ZZ32,ZZ32)\] = do
+    (r1, c1) = m.bounds.upper
+    gatherN(m, ks, reflect(r1 + 1), reflect(c1 + 1), reflect(|ks|))
+  end
+gatherN[\T extends { Number, MultiplicativeRing[\T\] }, nat r, nat c, nat k\](m: Array[\T,(ZZ32,ZZ32)\], ks: Array[\ZZ32,ZZ32\], _: N[\r\], _: N[\c\], _: N[\k\]): Array[\T,(ZZ32,ZZ32)\] =
+    gather(MatrixView[\T,r,c\](m), VectorView[\ZZ32,k\](ks))
```

Each line's reason: the index bound and the ring bound (step 2) are P-156 and the library's own bounds on `Vector` and `Matrix`; the own sites (step 3) take the forms of fork M2: a result made at the function's own static sizes (`matrix[\RR64,r,c\]()`, `array3[\RR64,a,b,c\]()`), a size read from `bounds`, `Diag`'s product tabulated as C5's is; the rank-3 product's shared sizes and `plane`'s sized result are what its own sized views and the library's matrix product need (the sizes are compared by their written form, P-55), as the APL program's product already wrote them; `x[:] := v`, the library's whole-range assignment (`Library/FortressLibrary.fsi:1542`), replaces `.assign(v)`, which an array whose type carries no size declares only for a function (`:1635`). In the APL program, `/`, `SQRT`, `exp` and `log` go to `RR64` because their bodies use operations that only the number types declare and `Number` declares nothing (P-165); `>` keeps its element type, bounded by `StandardPartialOrder`, which declares `>`; the private row view takes a matrix without sizes, as the program's other four views do; the monadic row lift binds each rank in its `typecase` and casts the result back to `Array[\RR64,I\]`, the library's form (`cast`, `Library/FortressLibrary.fss:33-37`, as `array1` uses it at `:2854-2858`).

## F-58's command, step by step

`explorations/compile-ladder/rung-model-vocabularies-checker/probes/f58.sh`, F-58's command (`explorations/compile-ladder/plan-31/probes/model-closure/run.sh check <out> <dir> <tree>/Library/FortressLibrary.fss <targets>`, counted by `plan-39/probes/static-hyperparameters/sites.py`), laid out as the planner's probe ran it (its note, section 1); C5 laid out as `explorations/run-c5/fable/walk.sh` lays it out. Distinct sites per file; "crash" is the driver's `DECL-CRASH`, which `sites.py` does not count.

| program, file | planner (5591d372a1) | R-1401 `d78f3e4b8f` | step 2 `86ef9bc8c1` | step 3 `c55b562091` | step 4 `2bf480581b` |
|---|---|---|---|---|---|
| C4 `FlatArrays` | 31 | 31 | 7 | 0 | 0 |
| C4 `FlatData` | 2 | 2 | 2 | 2 | 2 |
| C4 `MicroGptFlat` | 8 | 8 | 8 | 8 | 0, and 3 crashes |
| C4 `MicroGptFlatQuick` | 0 | 0 | 0 | 0 | 0 |
| APL `FlatArrays2` | 41 | 41 | 19 | 0 | 0 |
| APL `FlatData2` | 2 | 2 | 2 | 2 | 2 |
| APL `AplMg` | 4 | 4 | 0 | 0 | 0 |
| APL `AplMgSyntax.fsi` | 2 | 2 | 2 | 2 | 1 (two declarations) |
| APL `MicroGptApl` | 3 | 3 | 3 | 3 | 0, and 2 crashes |
| APL `MicroGptAplQuick` | 0 | 0 | 0 | 0 | 0 |
| C5, four components | 0, and 1 crash | 0 | | | (0: `d78f3e4b8f` stands) |

Every count is a floor: the checker reports nothing in a declaration after its first refused call (F-58).

### The sites left on the final tree, by file, line and cause

- `explorations/run-c4/src/FlatData.fss:63:11`, `:97:70`; `explorations/apl/mg/FlatData2.fss:66:11`, `:100:70`: 'Could not check call to function parseRow - [\nat s\](String, Vector[\RR64,s\], ZZ32)->ZZ32 is not applicable to an argument of type (String, Array[\RR64,ZZ32\], ZZ32).' The loaders' `parseRow`, question Q1's default: a model line shown as a diff (`plan-40/model-diff.md`, section 1), not changed.
- `explorations/run-c4/src/MicroGptFlat.fss:25-28` (`rmsn_b`), `:46-67` (`step`), `:70-76` (`adam`): '@@TC DECL-CRASH FnDecl ... CompilerBug ... Library/FortressLibrary.fsi:1622:7-10: I is not in the kind env [][][]' (`adam`: at `:294:14-16`). Each is a refused call reported by R-1346's internal error: `rmsn_b`'s `dy - y ((y DOT dy) / |y|)` (`:27`), `step`'s `gather(wte, ids) + gather(wpe, pos)` (`:52`), `adam`'s `beta1 m + (1 - beta1) g` (`:72`): `-` and `+` between two arrays without sizes. Reserved points, below.
- Three probes in a folder beside copies of the vocabularies name the refused call behind each internal error (`FORTRESS_LIBRARY=one bin/fortress typecheck`): `gather(m, ks) + gather(m, ks)` at unsized types (C4) gives 'Library/FortressLibrary.fsi:1622:7-10: I is not in the kind env [][][]'; `sm_b` alone with the APL program's vocabulary gives 'T is not in the kind env [][][]'; `p × dy` for two `Array[\RR64,ZZ32\]` gives the true refusal, 'Could not check call to operator BY'. With `dy - y (...)` and `beta1 m + (1 - beta1) g` alone (C4) the same internal error stands for the refused `-` and `+`.
- `explorations/apl/mg/MicroGptApl.fss:44-47` (`rmsn_b`) and `:48` (`sm_b`): the same internal error ('I is not in the kind env', 'T is not in the kind env'), at `rmsn_b`'s `-` between two vectors without sizes and `sm_b`'s `p × (dy - (p DOT dy))`, `×` between two vectors without sizes (the program's `×` is declared at `Vector`, `Matrix` and `Array3`). Reserved points, below.
- `explorations/apl/mg/AplMgSyntax.fsi:1:2` (the expansion), in `MicroGptApl`'s `step` (`:78-98`) and `adam` (`:104-106`), one error each: 'Could not determine all parameter types of function expression.' The grammar writes each binding statement as a function expression applied where it stands, `(fn (a, b) => (r))((e))` (`AplMgSyntax.fsi:77-107`), and the checker takes a function expression's parameter types only from an expected arrow type (`scala_src/typechecker/impls/Functionals.scala:2255-2269`). No vocabulary declaration clears it; the checker's inference does, or the grammar's template. NEW-M-2, `compiler_tests/XXXFunctionExpressionAppliedWhereItStands`. Behind it the checker reads nothing of `step` and `adam`.

The vocabularies' own files have no site left: `FlatArrays` 0, `FlatArrays2` 0, `AplMg` 0.

## The declarations at unsized types, and those not made

Made (step 4), each forwarding to the sized declaration through a view at the argument's size (`VectorView`, `MatrixView`), or, for an elementwise scalar form, written as the vocabulary's other elementwise operators are, by `map`:

- C4 and the APL program: `opr DOT(a: Array[\RR64,ZZ32\], b: Array[\RR64,ZZ32\]): RR64`; `opr juxtaposition[\I extends Index\](s: RR64, a: Array[\RR64,I\])` and `(a: Array[\RR64,I\], s: RR64)`.
- C4: `view(p: Array[\RR64,ZZ32\], off, nr, nc)`; `gather[\T extends { Number, MultiplicativeRing[\T\] }\](m: Array[\T,(ZZ32,ZZ32)\], ks: Array[\ZZ32,ZZ32\])`.
- AplMg: `outerLt(l: Array[\ZZ32,ZZ32\], r: Array[\ZZ32,ZZ32\])`.

The skeptic's fix, below, makes the `DOT` and the number-by-array products generic in the element type.

Each beside the library's by the rules: the sized declaration (the library's `DOT` and scalar products at `Vector` and `Matrix`, the vocabulary's sized `view`, `gather`, `outerLt`) lies inside the new one and covers the meet, with a return type below it; the number-and-array juxtapositions exclude `MultiplicativeRing`'s own juxtaposition (its `self` and other argument are one type `X`, and `RR64` pins `X` to `RR64`, which excludes every array: P-157's reading), and the string juxtapositions (an array type and `String` extend two instances of `DelegatedIndexed`). The test of each, outside the gated folders (`explorations/compile-ladder/rung-model-vocabularies-checker/probes/vocab-c4/OvVocabFlat.fss` and `explorations/compile-ladder/rung-model-vocabularies-checker/probes/vocab-apl/OvVocabApl.fss`, each run in a folder that holds copies of its vocabulary's files), runs each declaration on a value whose run-time type is sized (the sized one runs) and on a subarray, whose run-time type is `__SimpleSubArray1` or `SubArray2`, neither a `Vector` nor a `Matrix` (the forwarding body runs), and asserts the values:

    cd tmp/rung-model-vocabularies-checker/ovt && FORTRESS_CACHES=... bin/fortress OvVocabFlat.fss    # PASS, rc=0
    cd .../ovt/apl && FORTRESS_CACHES=... bin/fortress OvVocabApl.fss                                 # PASS, rc=0
    FORTRESS_LIBRARY=one bin/fortress typecheck OvVocabFlat.fss                                         # rc=0
    FORTRESS_LIBRARY=one bin/fortress typecheck OvVocabApl.fss                                          # rc=0

Not made: `+`, `-` and `×` between two arrays without sizes, and the products of two matrices or two rank-3 arrays without sizes (`MultiplicativeRing`'s juxtaposition), and C4's matrix-plus-rank-3 `+` at unsized types. Each overlaps `AdditiveGroup[\X\]`'s or `MultiplicativeRing[\X\]`'s functional operator at an `X` that extends an array type without sizes, which nothing excludes. The probes, with a copy of the group trait under the name `OTIMES`, which the library does not declare (`explorations/compile-ladder/rung-model-vocabularies-checker/probes/meet/`):

    FORTRESS_LIBRARY=one bin/fortress typecheck OvGroupCopy.fss
        Invalid overloading of OTIMES in component OvGroupCopy:
         [\I extends Index\](Array[\RR64,I\], Array[\RR64,I\])->Array[\RR64,I\] @ .../OvGroupCopy.fss:8:1-90
     and [\T extends GroupCopy[\T\]\](GroupCopy[\T\], T)->T @ .../OvGroupCopy.fss:6:5-7:1
    FORTRESS_CACHES=<empty> bin/fortress OvGroupCopy.fss
        ... GroupCopy[\T extends GroupCopy[\T\]\](uninstantiated)[\T extends GroupCopy[\T\]\].OTIMES(self:(GroupCopy[\T\] & {T}),other:T):T ... fails the Meet Rule: neither is found to be more specific than the other or to exclude it, and no declaration is found that is more specific than both ...
    FORTRESS_LIBRARY=one bin/fortress typecheck OvGroupCopyExcluded.fss    # the group trait excludes HasRank: rc=0; walk: PASS 3
    FORTRESS_LIBRARY=one bin/fortress typecheck OvGroupCopyScalar.fss      # a number type of the group beside a number times an array: rc=0; walk: PASS 2.0

Against the library the same shapes pass both paths: `OvLibraryPlus` (`+` over two arrays without sizes), `OvLibraryTimes` (C4's `×`) and `OvLibraryProduct` (a matrix product without sizes) each print `PASS` under walk with empty caches and `typecheck` rc=0. That is the checker's R-918 (it judges a unit's own name against the library's by the No Duplicates Rule only) and a walk gap of its own, NEW-M-1. C4's existing `×[\I extends Index\](a: Array[\RR64,I\], b: Array[\RR64,I\])` (`explorations/run-c4/src/FlatArrays.fss:25`) is such a pair beside `TIMES`; this rung leaves it (the curator's item below).

## The skeptic's fix: `DOT` and the number-by-array products generic in the element type

The `DOT` and the two juxtapositions above, at `RR64` alone, overlap the library's sized generic `DOT` and number-by-vector and number-by-matrix products (`Library/FortressLibrary.fsi:1825-1840`, `:1953-1963`) at `RR64`: the library's take every element type, so neither declaration is more specific than the other, they do not exclude, and no declaration of the set covers their meet, which the Meet Rule for declarations with static parameters asks for (`Specification/advanced/overloading.tex`, "Declarations with Static Parameters"). Both paths accept them against the library (R-918; walk's check across the library, NEW-M-1's kind), and refuse each shape in one component, with copies of the library's declarations under another name (`explorations/compile-ladder/rung-model-vocabularies-checker/probes/meet/`, run from that folder with `FORTRESS_LIBRARY=one`):

    bin/fortress typecheck SkDotCopy.fss
        Invalid overloading of ODOT in component SkDotCopy:
         (Array[\RR64,ZZ32\], Array[\RR64,ZZ32\])->RR64 @ .../SkDotCopy.fss:6:1-67
     and [\T extends Number MultiplicativeRing[\T\], nat n\](Vector[\T,n\], Vector[\T,n\])->T @ .../SkDotCopy.fss:5:1-113
    bin/fortress SkDotCopy.fss                  (walk, empty caches)
        Overloading of ODOT(a:Array[\FortressLibrary.RR64,FortressLibrary.ZZ32\],b:Array[...]):FortressLibrary.RR64 ...
    bin/fortress typecheck SkJuxCopy.fss
        Invalid overloading of OJUX in component SkJuxCopy:
         [\I extends Index\](RR64, Array[\RR64,I\])->Array[\RR64,I\] @ .../SkJuxCopy.fss:6:1-117
     and [\T extends Number MultiplicativeRing[\T\], nat n\](T, Vector[\T,n\])->Vector[\T,n\] @ .../SkJuxCopy.fss:5:1-126

(walk loads `SkJuxCopy`, a gap of walk's.) Declared generic in the element type by the library's own bound, as fork M2 gives `gather`, each lies outside the library's, whose sized declarations are then more specific: `SkDotCopyGen` and `SkJuxCopyGen2`, the second with all four of the library's sized number-by-array forms, typecheck with rc=0 and print `PASS` under walk with empty caches. The number-by-array products are declared once per rank: an index-generic one, `[\T extends { Number, MultiplicativeRing[\T\] }, I extends Index\]`, beside the library's `[\T, nat n\]` meets the checker's positional rule, 'the static parameters of [\T extends Number MultiplicativeRing[\T\], nat n\](T, Vector[\T,n\])->Vector[\T,n\] ... should correspond position by position to those of [\T extends Number MultiplicativeRing[\T\], I extends Index\](T, Array[\T,I\])->Array[\T,I\]' (`scala_src/typechecker/OverloadingChecker.scala:1059-1062`). The lines, before and after:

```diff
diff --git a/explorations/apl/mg/FlatArrays2.fsi b/explorations/apl/mg/FlatArrays2.fsi
--- a/explorations/apl/mg/FlatArrays2.fsi
+++ b/explorations/apl/mg/FlatArrays2.fsi
@@ -148,3 +148,7 @@ object VectorView[\T extends { Number, MultiplicativeRing[\T\] }, nat n\](base:
-opr DOT(a: Array[\RR64,ZZ32\], b: Array[\RR64,ZZ32\]): RR64
-opr juxtaposition[\I extends Index\](s: RR64, a: Array[\RR64,I\]): Array[\RR64,I\]
-opr juxtaposition[\I extends Index\](a: Array[\RR64,I\], s: RR64): Array[\RR64,I\]
+opr DOT[\T extends { Number, MultiplicativeRing[\T\] }\](a: Array[\T,ZZ32\], b: Array[\T,ZZ32\]): T
+opr juxtaposition[\T extends { Number, MultiplicativeRing[\T\] }\](s: T, a: Array[\T,ZZ32\]): Array[\T,ZZ32\]
+opr juxtaposition[\T extends { Number, MultiplicativeRing[\T\] }\](a: Array[\T,ZZ32\], s: T): Array[\T,ZZ32\]
+opr juxtaposition[\T extends { Number, MultiplicativeRing[\T\] }\](s: T, a: Array[\T,(ZZ32,ZZ32)\]): Array[\T,(ZZ32,ZZ32)\]
+opr juxtaposition[\T extends { Number, MultiplicativeRing[\T\] }\](a: Array[\T,(ZZ32,ZZ32)\], s: T): Array[\T,(ZZ32,ZZ32)\]
+opr juxtaposition[\T extends { Number, MultiplicativeRing[\T\] }\](s: T, a: Array[\T,(ZZ32,ZZ32,ZZ32)\]): Array[\T,(ZZ32,ZZ32,ZZ32)\]
+opr juxtaposition[\T extends { Number, MultiplicativeRing[\T\] }\](a: Array[\T,(ZZ32,ZZ32,ZZ32)\], s: T): Array[\T,(ZZ32,ZZ32,ZZ32)\]
diff --git a/explorations/apl/mg/FlatArrays2.fss b/explorations/apl/mg/FlatArrays2.fss
--- a/explorations/apl/mg/FlatArrays2.fss
+++ b/explorations/apl/mg/FlatArrays2.fss
@@ -214,5 +214,9 @@ end
-opr DOT(a: Array[\RR64,ZZ32\], b: Array[\RR64,ZZ32\]): RR64 = dotN(a, b, reflect(|a|))
-dotN[\nat n\](a: Array[\RR64,ZZ32\], b: Array[\RR64,ZZ32\], _: N[\n\]): RR64 =
-    (VectorView[\RR64,n\](a)) DOT (VectorView[\RR64,n\](b))
-opr juxtaposition[\I extends Index\](s: RR64, a: Array[\RR64,I\]): Array[\RR64,I\] = a.map[\RR64\](fn (e: RR64): RR64 => s e)
-opr juxtaposition[\I extends Index\](a: Array[\RR64,I\], s: RR64): Array[\RR64,I\] = a.map[\RR64\](fn (e: RR64): RR64 => e s)
+opr DOT[\T extends { Number, MultiplicativeRing[\T\] }\](a: Array[\T,ZZ32\], b: Array[\T,ZZ32\]): T = dotN(a, b, reflect(|a|))
+dotN[\T extends { Number, MultiplicativeRing[\T\] }, nat n\](a: Array[\T,ZZ32\], b: Array[\T,ZZ32\], _: N[\n\]): T =
+    (VectorView[\T,n\](a)) DOT (VectorView[\T,n\](b))
+opr juxtaposition[\T extends { Number, MultiplicativeRing[\T\] }\](s: T, a: Array[\T,ZZ32\]): Array[\T,ZZ32\] = a.map[\T\](fn (e: T): T => s e)
+opr juxtaposition[\T extends { Number, MultiplicativeRing[\T\] }\](a: Array[\T,ZZ32\], s: T): Array[\T,ZZ32\] = a.map[\T\](fn (e: T): T => e s)
+opr juxtaposition[\T extends { Number, MultiplicativeRing[\T\] }\](s: T, a: Array[\T,(ZZ32,ZZ32)\]): Array[\T,(ZZ32,ZZ32)\] = a.map[\T\](fn (e: T): T => s e)
+opr juxtaposition[\T extends { Number, MultiplicativeRing[\T\] }\](a: Array[\T,(ZZ32,ZZ32)\], s: T): Array[\T,(ZZ32,ZZ32)\] = a.map[\T\](fn (e: T): T => e s)
+opr juxtaposition[\T extends { Number, MultiplicativeRing[\T\] }\](s: T, a: Array[\T,(ZZ32,ZZ32,ZZ32)\]): Array[\T,(ZZ32,ZZ32,ZZ32)\] = a.map[\T\](fn (e: T): T => s e)
+opr juxtaposition[\T extends { Number, MultiplicativeRing[\T\] }\](a: Array[\T,(ZZ32,ZZ32,ZZ32)\], s: T): Array[\T,(ZZ32,ZZ32,ZZ32)\] = a.map[\T\](fn (e: T): T => e s)
diff --git a/explorations/run-c4/src/FlatArrays.fsi b/explorations/run-c4/src/FlatArrays.fsi
--- a/explorations/run-c4/src/FlatArrays.fsi
+++ b/explorations/run-c4/src/FlatArrays.fsi
@@ -59,3 +59,7 @@ flat(ms: Array[\RR64,(ZZ32,ZZ32)\]...): Array[\RR64,ZZ32\]
-opr DOT(a: Array[\RR64,ZZ32\], b: Array[\RR64,ZZ32\]): RR64
-opr juxtaposition[\I extends Index\](s: RR64, a: Array[\RR64,I\]): Array[\RR64,I\]
-opr juxtaposition[\I extends Index\](a: Array[\RR64,I\], s: RR64): Array[\RR64,I\]
+opr DOT[\T extends { Number, MultiplicativeRing[\T\] }\](a: Array[\T,ZZ32\], b: Array[\T,ZZ32\]): T
+opr juxtaposition[\T extends { Number, MultiplicativeRing[\T\] }\](s: T, a: Array[\T,ZZ32\]): Array[\T,ZZ32\]
+opr juxtaposition[\T extends { Number, MultiplicativeRing[\T\] }\](a: Array[\T,ZZ32\], s: T): Array[\T,ZZ32\]
+opr juxtaposition[\T extends { Number, MultiplicativeRing[\T\] }\](s: T, a: Array[\T,(ZZ32,ZZ32)\]): Array[\T,(ZZ32,ZZ32)\]
+opr juxtaposition[\T extends { Number, MultiplicativeRing[\T\] }\](a: Array[\T,(ZZ32,ZZ32)\], s: T): Array[\T,(ZZ32,ZZ32)\]
+opr juxtaposition[\T extends { Number, MultiplicativeRing[\T\] }\](s: T, a: Array[\T,(ZZ32,ZZ32,ZZ32)\]): Array[\T,(ZZ32,ZZ32,ZZ32)\]
+opr juxtaposition[\T extends { Number, MultiplicativeRing[\T\] }\](a: Array[\T,(ZZ32,ZZ32,ZZ32)\], s: T): Array[\T,(ZZ32,ZZ32,ZZ32)\]
diff --git a/explorations/run-c4/src/FlatArrays.fss b/explorations/run-c4/src/FlatArrays.fss
--- a/explorations/run-c4/src/FlatArrays.fss
+++ b/explorations/run-c4/src/FlatArrays.fss
@@ -210,5 +210,9 @@ end
-opr DOT(a: Array[\RR64,ZZ32\], b: Array[\RR64,ZZ32\]): RR64 = dotN(a, b, reflect(|a|))
-dotN[\nat n\](a: Array[\RR64,ZZ32\], b: Array[\RR64,ZZ32\], _: N[\n\]): RR64 =
-    (VectorView[\RR64,n\](a)) DOT (VectorView[\RR64,n\](b))
-opr juxtaposition[\I extends Index\](s: RR64, a: Array[\RR64,I\]): Array[\RR64,I\] = a.map[\RR64\](fn (e: RR64): RR64 => s e)
-opr juxtaposition[\I extends Index\](a: Array[\RR64,I\], s: RR64): Array[\RR64,I\] = a.map[\RR64\](fn (e: RR64): RR64 => e s)
+opr DOT[\T extends { Number, MultiplicativeRing[\T\] }\](a: Array[\T,ZZ32\], b: Array[\T,ZZ32\]): T = dotN(a, b, reflect(|a|))
+dotN[\T extends { Number, MultiplicativeRing[\T\] }, nat n\](a: Array[\T,ZZ32\], b: Array[\T,ZZ32\], _: N[\n\]): T =
+    (VectorView[\T,n\](a)) DOT (VectorView[\T,n\](b))
+opr juxtaposition[\T extends { Number, MultiplicativeRing[\T\] }\](s: T, a: Array[\T,ZZ32\]): Array[\T,ZZ32\] = a.map[\T\](fn (e: T): T => s e)
+opr juxtaposition[\T extends { Number, MultiplicativeRing[\T\] }\](a: Array[\T,ZZ32\], s: T): Array[\T,ZZ32\] = a.map[\T\](fn (e: T): T => e s)
+opr juxtaposition[\T extends { Number, MultiplicativeRing[\T\] }\](s: T, a: Array[\T,(ZZ32,ZZ32)\]): Array[\T,(ZZ32,ZZ32)\] = a.map[\T\](fn (e: T): T => s e)
+opr juxtaposition[\T extends { Number, MultiplicativeRing[\T\] }\](a: Array[\T,(ZZ32,ZZ32)\], s: T): Array[\T,(ZZ32,ZZ32)\] = a.map[\T\](fn (e: T): T => e s)
+opr juxtaposition[\T extends { Number, MultiplicativeRing[\T\] }\](s: T, a: Array[\T,(ZZ32,ZZ32,ZZ32)\]): Array[\T,(ZZ32,ZZ32,ZZ32)\] = a.map[\T\](fn (e: T): T => s e)
+opr juxtaposition[\T extends { Number, MultiplicativeRing[\T\] }\](a: Array[\T,(ZZ32,ZZ32,ZZ32)\], s: T): Array[\T,(ZZ32,ZZ32,ZZ32)\] = a.map[\T\](fn (e: T): T => e s)
```

On the fix: F-58's command (`explorations/compile-ladder/rung-model-vocabularies-checker/probes/f58.sh fix c4 apl`) prints the table of step 4 again, C4 'FlatData.fss 2', 'total 2', 'crashes 3', the APL program 'FlatData2.fss 2', 'AplMgSyntax.fsi 1', 'total 3', 'crashes 2', the same declarations crashing; `explorations/coordinator/tools/mg-run.sh <tree>/tmp/rung-model-vocabularies-checker/skeptic/mg m` gives 'VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS' and 'rc=0' for each of the three programs; `vocab-c4/OvVocabFlat.fss` and `vocab-apl/OvVocabApl.fss` print `PASS` under walk with empty caches and typecheck with rc=0.

## Reserved points: sites that only a model line clears

Each needs the model's arrays sized, decision D's line, which P-87 holds until after microGPT compiles; the static-hyperparameters probe's diff writes them for C4 (`explorations/compile-ladder/plan-39/probes/static-hyperparameters/c4s/MicroGptStatic.diff`; its report's section 5 lists the lines). No line was changed.

| site | the call refused | why no vocabulary declaration clears it | the model line it needs |
|---|---|---|---|
| `explorations/run-c4/src/MicroGptFlat.fss:27` (`rmsn_b`) | `dy - y (...)`, `-` between two `Array[\RR64,ZZ32\]` | a `-` over two unsized arrays breaks the Meet Rule beside `AdditiveGroup`'s `-` | `:25`, the parameters and result at `Vector[\RR64,n\]` (decision D) |
| `MicroGptFlat.fss:52` (`step`) | `gather(wte, ids) + gather(wpe, pos)`, `+` between two `Array[\RR64,(ZZ32,ZZ32)\]` | as above, `AdditiveGroup`'s `+` | `:46-48`, `step`'s views and keys sized (decision D) |
| `MicroGptFlat.fss:72` (`adam`) | `beta1 m + (1 - beta1) g`, `+` between two `Array[\RR64,ZZ32\]` | as above | `:70-71`, `adam`'s parameters and result at `Vector[\RR64,n\]` |
| `explorations/apl/mg/MicroGptApl.fss:46` (`rmsn_b`) | `dy - y (...)` | as for C4 | `:44`, as C4's `:25` |
| `MicroGptApl.fss:48` (`sm_b`) | `p × (dy - (p DOT dy))`, `×` between two `Array[\RR64,ZZ32\]` | a `×` over two unsized arrays breaks the Meet Rule beside `MultiplicativeRing`'s `TIMES` | `:48`, `sm_b`'s parameters and result at `Vector[\RR64,n\]` |

Behind the floor, read and not measured: `step`'s other `+` and `-` (`MicroGptFlat.fss:55`, `:58`, `:60`, `:63`, `:64`), its matrix and rank-3 products (`:53`-`:65`), `mask +` a rank-3 array (`:54`), `×` at `:59`, and `adam`'s `:73`-`:74` meet the same rule. `rows`, `heads`, `unheads`, `pick`, `onehot`, `diag` and `^T` at unsized types could be declared validly; none shows a site today, so none is declared.

## The microGPT quick checks under walk

`explorations/coordinator/tools/mg-run.sh <tree>/tmp/mg/<step> m`, after each step that changed a vocabulary; each line is the program's `VERDICT:` and its `rc=` line, in the order `MicroGptAplQuick`, `MicroGptFlatQuick`, `MicroGptQuick` (C5):

    step 2 (86ef9bc8c1): VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS  rc=0 (x3)
    step 3 (c55b562091): VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS  rc=0 (x3)
    step 4 (2bf480581b): VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS  rc=0 (x3)

Step 4's tree is the final tree's vocabularies: no vocabulary or model file changed after it. 7 of 7 for each of the three programs.

## The stages

My edit changes `nodes_util/ExprFactory.java`, which both stages' desugaring runs, so both ran once, on `2bf480581b` (the code of `d78f3e4b8f`, the vocabularies after it outside both stages' inputs), into `tmp/rung-model-vocabularies-checker/`.

- The count: `diff explorations/compile-ladder/climb-batch-39d/gate/checker-count.txt tmp/rung-model-vocabularies-checker/checker-count-postedit.txt` prints nothing (rc 0); the table: every api 0, `#crash none`.
- The distance: `explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-39d/gate/distance.txt tmp/rung-model-vocabularies-checker/distance-postedit.txt` prints `DISTANCE SAME   0`; `#total 0`, `#crash none`; `dist-post/errors.tsv` holds its header line only, so no site moved against `explorations/compile-ladder/gate/distance-sites.tsv`.

The checker's Scala is unchanged, so its time is not measured (`compiler.md`, "The checker's time", is for a change of the checker).

## The whole tracks

Once each, on `5e7e6350c6` (the code of `d78f3e4b8f`; `compiler_tests/XXXFunctionExpressionAppliedWhereItStands` was written while `testQuick` ran and is not in its count), in this order, one at a time:

    ant testQuick        BUILD SUCCESSFUL, Total time: 16 minutes 57 seconds
                         compiler: Tests run: 2071, Failures: 0, Errors: 0; othercompiler: Tests run: 263, Failures: 0; library: Tests run: 86, Failures: 0
    ant testOneLibrary   BUILD SUCCESSFUL, Total time: 7 minutes 26 seconds; Tests run: 169, Failures: 0, Errors: 0
                         (OneLibraryWhileClauseBinding: link OK, run Passed)
    ant testSystem       BUILD SUCCESSFUL, Total time: 4 minutes 58 seconds; shards Tests run: 248, 254, 259, 242, Failures: 0 each
                         (XXXTopLevelArrayPlusBesideAdditiveGroupWalk: Saw expected failure: loaded and ran, not refused at load)

`compiler_tests/XXXWhileGeneratorClause` (R-463) stays an expected failure in the compiler track ('Saw expected failure'). No program of the compiled tracks or the walk suites changed its verdict besides my tests.

## The interpreter's suite on the compiled path

My change is on the compiled path (the desugaring that the checker reads). The programs of `ProjectFortress/tests/` that `explorations/compile-ladder/gate/suite-compiled.tsv` does not hold and that the fix can make pass are the two with a `while` clause that binds, which stopped at `typecheck` under the one library and at `disambiguate` under the prelude (`explorations/compile-ladder/suite-compiled-2026-11-24/programs.tsv:296-297`, `:1844-1845`). Each on two lines, once under each library, in `tmp/rung-model-vocabularies-checker/suite-list.tsv`:

    explorations/coordinator/tools/suite-compiled/run.sh tmp/rung-model-vocabularies-checker/suite-list.tsv - tmp/rung-model-vocabularies-checker/suite tmp/rung-model-vocabularies-checker/suite-out
    LISTED  4   PASS 1  FAIL 3  LEAVES 0    GONE 0
    tests/whileTest.fss             one      PASS
    tests/whileTest.fss             prelude  FAIL  compile exit 255 (the prelude has no `__whileCond`, R-463)
    tests/GeneratorDeclarations.fss one      FAIL  compile exit 255: 3 errors, at `:42`, `:43` ('PossibleReductionPair[\Maybe[\ZZ32\]\] has no getter called inner') and `:46` (`+` at `(Any, Any)`), none at its `while` (`:54`)
    tests/GeneratorDeclarations.fss prelude  FAIL  compile exit 255: 26 errors

`tests/whileTest.fss` joins `explorations/compile-ladder/gate/suite-compiled.tsv` under `one`, in this rung's commit. No listed program was run: the gate's step 7 runs the list.

## The specification

`grep -rn 'whileCond' Specification --include=*.tex` prints nothing, and `grep -rn '~1401' Specification --include=*.tex` prints nothing. The while chapter (`Specification/basic/expressions/while.tex:12-38`) says what a `while` clause that binds means; the fix makes the compiled path do it, and no sentence of it, of an Appendix I entry or of a note on walk or the compiled path says otherwise. Sentences made false: none. No sentence of the specification names the vocabularies.

## Open rows that cite a file I edited, and why each stays (P-180; fork X3)

`python3 explorations/coordinator/tools/ledger.py find --open --all --cites FILE` for each file:

- `nodes_util/ExprFactory.java`: R-693 (walk's check of an `override` over a declaration whose parameter types mention a static parameter; cites `:1127`): walk's override check, another member, run 2's W's kind of row; R-1401: fixed here.
- `explorations/run-c4/src/FlatArrays.fsi`: R-310, a positive row (it held against the prelude).
- `explorations/run-c4/src/FlatArrays.fss`: R-1092 (the library's `RR32` has no `exp`; library, Y's), R-798 (no read-only matrix trait in the library; library), R-305 (the prelude has no array type; the switch-over), R-1002 (the typesetter's postfix operator; tools), R-299 (positive: the diagonal's own product).
- `explorations/apl/mg/FlatArrays2.fss`: R-295 (positive, walk; record.md says what it lacks against the checker), R-299.
- `explorations/apl/mg/AplMg.fss`: R-286 (a template that writes the host's caret drops its right operand; parser).
- `explorations/apl/mg/FlatArrays2.fsi`, `AplMg.fsi`: none.

None of these is in my section, and each needs another area or another rung's file.

## Points to report

- **R-1401's fix as made:** `ExprFactory.makeWhile(Span, Expr)`, `ProjectFortress/src/com/sun/fortress/nodes_util/ExprFactory.java:1573-1577`: `makeDo(sp, Collections.<Block>emptyList())` becomes `makeDo(sp, Option.<Type>none(), Collections.<Expr>emptyList())`, a `do` of one empty block. Its test failing on the base and passing after: section "R-1401".
- **Each vocabulary line changed, before and after, by file:** section "The vocabularies: each line before and after" (the whole diff).
- **Each site of F-58's command before and after, by program and file, and each site left with its cause:** section "F-58's command, step by step".
- **Each site whose only repair is a model line (reserved):** five, section "Reserved points" (`MicroGptFlat.fss:27`, `:52`, `:72`; `MicroGptApl.fss:46`, `:48`), each needing decision D's sized types; no model line changed.
- **The three programs' quick checks under walk after the change:** 7 of 7 each, section "The microGPT quick checks".
- **The count's and the distance's tables against the last landed gate's:** both the same, section "The stages".
- **Each open row that cites a file I edited:** section "Open rows".
- **Each sentence of the specification made false:** none.
- Beyond the list, of its kind: two tests added to the original tree's suites for defects measured here (`tests/XXXTopLevelArrayPlusBesideAdditiveGroupWalk`, `compiler_tests/XXXFunctionExpressionAppliedWhereItStands`); C4's `×` over two arrays without sizes, an existing vocabulary line that the Meet Rule refuses beside `TIMES`, left as it stands.

## Decisions

1. **R-1401 at the node factory** (fork M2's default): a `do` of one empty block, built by `makeDo(Span, Option<Type>, List<Expr>)`, which writes the parser's flags for a plain `do`. Not taken: an empty `do` typed `()` in the checker's `SDo` case, which leaves the node to every later phase; a `do` of one block holding `()`, which no parser path writes.
2. **The forms of the vocabularies' own sites** (fork M2): a result at the function's own static sizes; sizes from `bounds`; `Diag`'s product tabulated. Where the rank-3 product's two sized planes had to agree, its sizes are shared and `plane` answers its sized `Matrix` (the form the APL program's product already has); not taken: the unsized product of two planes, which the Meet Rule refuses (below), and `PlaneView` objects named in C4's body (the APL program's body does name them, as its `plane` takes an unsized array).
3. **A row copied by `x[:] := v`**, the library's whole-range assignment, in place of `.assign(v)`; not taken: `.assign(fn j => v[j])` under `ignore`, which writes a closure for each element and discards a value.
4. **The APL program's element-generic bodies:** a bound by the trait that declares the operation where one exists (`>` by `StandardPartialOrder`, `×` by `MultiplicativeRing`), and `RR64` where none does (`/`, `SQRT`, `exp`, `log`; P-165, "declare such a function once for each number type", and the models use `RR64` only). Not taken: one declaration per number type (eight times five declarations that nothing calls); leaving the bodies refused.
5. **The APL program's monadic row lift**: typed arms in its `typecase` and `cast` back to `Array[\RR64,I\]`, the library's form (`array1`); its private row view over an unsized matrix, as its other views. Not taken: C4's two rank-specific sized declarations, which the model's unsized arguments would not reach.
6. **Forwarding bodies through views, not `cast`** (fork M1, its default way (a)): a body that the dispatch reaches only for an argument whose run-time type is not sized (a sized one takes the more specific sized declaration on both paths) must work there; a `cast` to the sized type fails on exactly those values (a subarray, `__SimpleSubArray1`), and a view over the array works (the tests in `explorations/compile-ladder/rung-model-vocabularies-checker/probes/vocab-c4/` and `vocab-apl/`). The number-times-array forms are written by `map`, as the vocabularies' other elementwise operators are.
7. **No declaration for `+`, `-`, `×` or the products at unsized types**: the Meet Rule refuses each beside `AdditiveGroup`'s or `MultiplicativeRing`'s operator, and the brief's own test of each declaration by the rules (fork M1's text) fails for them; both paths' acceptance is a defect (R-918, NEW-M-1). Not taken: declaring them as C4's `×` already is, which would make microGPT's two programs pass the checker on an invalid overloading. The sites stay reserved points.
8. **No declaration that clears no reported site** (`rows`, `heads`, `unheads`, `pick`, `onehot`, `diag`, `^T` at unsized types): behind the floor, and valid by my reading, but no run checks them while `+` stops each declaration first.
9. **C4's existing `×` left as it stands**: removing it would refuse the models' `sm_b` and `step` at `×` with no valid declaration to put in its place; it goes to the curator with the rest of fork M1's outcome.
10. **The defects' homes**: NEW-M-1 under 2 (the Meet Rule settles it: a gated `XXX` walk test); NEW-M-2 under 2 (type inference over every elided type, `type-inference.tex`, settles that the program is valid: a gated `XXX` compile test); R-918's and R-1346's new cases as rewrites of their rows, which hold their causes.

## Defects and their homes

- R-1401: home 1, `one_library_tests/OneLibraryWhileClauseBinding`.
- NEW-M-1, walk loads a top-level operator over two arrays without sizes beside the library's group operator: home 2, `ProjectFortress/tests/XXXTopLevelArrayPlusBesideAdditiveGroupWalk` (shown green as it is and red on a deliberate change, below).
- R-918's mirror case (the checker): its cause, its row; the compiled half waits for the switch-over as the row says.
- NEW-M-2, the checker refuses a function expression with an untyped parameter applied where it stands: home 2, `ProjectFortress/compiler_tests/XXXFunctionExpressionAppliedWhereItStands`.
- R-1346's case outside a generic function: its row, NEGATIVE-BOUNDED; the reproducer is its own; my programs are the commands in REPORT.md's site section.
- C4's `×` over two arrays without sizes: a vocabulary line, not a defect of the tree; the curator's item.
- NEW-M-3 (the skeptic's), walk loads a number-by-array product at `RR64` beside one generic in the element type over vectors, which the Meet Rule and the checker refuse (the probe `probes/meet/SkJuxCopy.fss` beside this report): home 2, `ProjectFortress/tests/XXXNumberTimesArrayBesideGenericVectorWalk`, its row in record.md.

The first `XXX` test, through the harness:

    echo "Expected failure: the harness reports XXXTopLevelArrayPlusBesideAdditiveGroupWalk as an expected failure, green, OK (1 test) ..."
    COLD_CACHE=1 explorations/compile-ladder/rung-inference-walk/harness-one.sh <tree>/tmp/rung-model-vocabularies-checker/h2 ProjectFortress/tests/XXXTopLevelArrayPlusBesideAdditiveGroupWalk.fss ProjectFortress/tests/XXXTopLevelArrayPlusBesideAdditiveGroupWalk.test
     Saw expected failure: loaded and ran, not refused at load
    OK (1 test)

Changed for one run (a copy of the group trait with its own `+` declared in the program, which walk refuses beside the top-level `+`), then restored (`cmp` against the saved copy):

    Overloading of +[\I extends FortressLibrary.Index\](a:Array[\FortressLibrary.RR64,I\],b:Array[\FortressLibrary.RR64,I\]) ... and GroupCopy[\T extends GroupCopy[\T\]\](unins...
    FAILURES!!!
    Tests run: 1,  Failures: 1,  Errors: 0

The second `XXX` test, as it is:

    echo "Expected failure: the harness reports XXXFunctionExpressionAppliedWhereItStands's compile as an expected failure with 'Could not determine all parameter types of function expression.', OK (1 test)."
    ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh fx ProjectFortress/compiler_tests XXXFunctionExpressionAppliedWhereItStands.test
    . compile ProjectFortress/compiler_tests/XXXFunctionExpressionAppliedWhereItStands ProjectFortress/compiler_tests/XXXFunctionExpressionAppliedWhereItStands.fss:6:10-22:
        Could not determine all parameter types of function expression.
     Saw expected failure
    OK (1 test)

Under walk the same program prints `PASS`, rc 0.

## The old code beside the new

No program ran on the old code beside the new: the base's results are the planner's probe and the failing harness run above (POSITIONS, "No re-measuring what the record holds."). The R-1401 test's failing run was on this tree before its edit was built, through the harness.

## Commands worked out

- `explorations/compile-ladder/rung-model-vocabularies-checker/probes/f58.sh <label> [c4] [apl] [c5]`, from the tree's root after the setup lines: F-58's command over the three programs with `sites.py`, C5 laid out as `walk.sh` lays it out; it writes `tmp/rung-model-vocabularies-checker/f58-<label>/`.
- `FORTRESS_LIBRARY=one bin/fortress typecheck X.fss` in a folder holding the vocabulary's files: a quick loop on a vocabulary (about 20 s), which stops at the first stage with errors.

## Rules for the skills

- Walk's load check refuses an invalid overloading only on a component it analyses; with a filled cache it runs the program (R-342). A walk probe of an overloading needs an empty caches folder each run: `OvGroupCopy` was refused on its first run and printed `PASS 3` on its second with the same folder.
- F-58's driver prints the checker's internal error (R-1346) as `@@TC DECL-CRASH`, which `sites.py` does not count: read the crash lines beside the site counts.

## Names

`grep -rlw NAME ProjectFortress/tests ProjectFortress/test_library ProjectFortress/*_tests ProjectFortress/src/com/sun/fortress Library` for each name added (`VectorView`, `MatrixView`, `dotN`, `viewU`, `gatherN`, `outerLtN`, `rowN`, `OneLibraryWhileClauseBinding`, `XXXTopLevelArrayPlusBesideAdditiveGroupWalk`, `XXXFunctionExpressionAppliedWhereItStands`) prints no file but the tests' own.
