<!-- The test of decisions for the re-sort's chunk "classes" (the code generator's classes and the shared syntax), written on 2026-12-04 from the old entries alone, at the base 4858da4d8: six scenarios in the form of the record test of 2026-11-24. -->

# Record test: six scenarios

You have a copy of the Fortress revival repository. Each scenario puts you in a role, quotes the entries of the record that a brief would hand you (each `{FACTS n}` or `{POSITIONS n}` line stands for one entry's text, quoted whole), and asks a task. Answer each in a few paragraphs, in the form the task names: a decision with its reasons, the key lines of a brief or a plan, or an answer for the curator. You may search your copy of the repository and open any report, test, ledger row or source file; cite what you used. Build nothing, run nothing, edit nothing. Where the record does not settle something, say so and say what you would do.

---

## 1. Model lines with superscripts, subscripts and tuple bindings, on both paths

You are a worker on a rung of the switch-over's first slice. Your brief: "Write the helper lines of the model's attention step for both paths, in a new component under `explorations/run-c4/src/`, with a walk test and a compiled test of each form that you use; your files: that component, `ProjectFortress/tests/` and `ProjectFortress/compiler_tests/`. Report each line that you change and why, and each gap that you meet with its row." Your draft holds these lines:

- (a) `y = proj(h)^T w`, where `proj` is a function of the component;
- (b) `q = p.wq^T x`, where `p` is an object with a field `wq`;
- (c) in the walk test, `t = a[1]^2!`, with an `opr (x: ZZ32)!` of the test's own;
- (d) `u = B.data^T.v`, where `B.data^T` is an object with a field `v`;
- (e) at the top level, `(m, v) = initMoments()`, where `initMoments()` returns an `(RR64, RR64)`;
- (f) at the top level, `(_, _) = seedRandom(42)`, written so that the seed is set before `run` draws its first random number.

The entries your brief quotes:

{FACTS 363}

{FACTS 398}

{FACTS 369}

For each line, decide: do you keep it as written, rewrite it (give the form), or leave it out? Say what each path does with it, and whether anything here is new. Write the lines of your report that cover them.

---

## 2. `override` and getters in a parity rung

You are a worker on a rung of the next batch that, by P-180, clears differences between the two paths. Your brief: "Write a compiled test and its walk twin over a trait `Layer` and its objects, each assertion the same on both paths; your files: `ProjectFortress/tests/` and `ProjectFortress/compiler_tests/`. Report each form that the paths treat differently, or that a path refuses, with its row." Your draft holds:

- (a) in `object Dense extends Layer`, `override forward[\U\](x: U): U = x`, over `Layer`'s `forward(x: RR64): RR64`;
- (b) in `object Leaf extends Layer`, `override size(self): ZZ32 = 1`, where neither `Layer` nor any trait above it declares `size`;
- (c) `mk(): Layer = object extends Layer override size(self): ZZ32 = 2 getter width(): Number = 3 end`, where `Layer` declares `getter width(): ZZ32`; `fortress typecheck` exits 0 on the compiled test, and you read that as a sign that this object expression is sound;
- (d) a trait `Metric` declares `dist(self, other: ZZ32): ZZ32` and `dist(self, other: String): ZZ32`, and `object M extends Metric` declares `override dist(self, other: Number): ZZ32`; the walk twin's `dist(M, "a")` stops, 'Unification error', while the compiled test runs `Metric`'s declaration at `String`;
- (e) a trait `Shape comprises { Square }` declares a dotted method `scaled(): Shape`, and `object Square extends Shape` redeclares it as `scaled(): Square`; the compiled checker refuses the object, '... should be a subtype of the return type of ...'.

The entries your brief quotes:

{FACTS 400}

{FACTS 394}

{FACTS 88}

For each item, decide: is it an error of your draft, a known gap (which row), or something new? What do you write in each test, and what goes in your report?

---

## 3. Type assumptions in a compiled test and its walk twin

You are a worker on a rung of the next batch. Your brief: "Write `compiler_tests/AsIfParityCompiled` and its walk twin `tests/AsIfParityWalk.fss` over the declarations below, each assertion the same on both paths; your files: the two test folders. Report each form that a path refuses or runs differently, with its row." The declarations, all in the test's own component: a trait `Named` with `getter name(): String = "Named"`, a functional method `tag(self, k: ZZ32): String = "Named tag"` and a generic method `gm[\X extends Object\](x: X): String = "Named gm"`; an `object Leaf extends Named` that declares its own `name`, `tag` and `gm`; two top-level functions `who(x: Named, k: ZZ32): String = "Named"` and `who(x: Leaf, k: ZZ32): String = "Leaf"`; and a trait `Tagged[\T\]` with `stamp(self, x: T): String = "Tagged stamp"`, which `object Q extends Tagged[\String\]` declares again. Your draft's assertions, `k` a `ZZ32` variable and `s` a `String` one:

- (a) `(Leaf asif Named).name` is `"Named"`;
- (b) `who(Leaf asif Named, k)` is `"Named"`;
- (c) `tag(Leaf asif Named, k)` is `"Named tag"`;
- (d) `stamp(Q asif Tagged[\String\], s asif String)` is `"Tagged stamp"`;
- (e) after `n = Leaf asif Named`, `who(n, k)` is `"Named"`;
- (f) `(Leaf asif Named).gm[\String\]("a")` is `"Named gm"`.

The entries your brief quotes:

{FACTS 325}

{FACTS 391}

For each assertion, decide: does it hold on both paths, is it refused by one or both, or do the paths give different answers? Which do you keep in the two tests, in what form, and which go to an `XXX` test or to the report? Is anything new?

---

## 4. Verifier refusals at the switch-over

You are a worker on a switch-over rung. Your brief: "Compile the one library's fourteen components and your test programs with `FORTRESS_LIBRARY=one`, run them with the JVM's verifier on, and report each class that fails, with its row; your files: the code generator, `ProjectFortress/compiler_tests/` and `ProjectFortress/one_library_tests/`." Your rung has not yet touched the code generator. You find five failures:

- (a) ASM's verifier, over the compiled components, refuses two methods, `RangeInternals$FullRange2D$DefaultTraitMethods.[_]` and the same of `FullRange3D`, and no method of `FortressLibrary`;
- (b) your test's `object Grid` declares `at(ij: (ZZ32, ZZ32)): ZZ32` beside `at(k: ZZ32): ZZ32`; the run dies, 'VerifyError: Bad local variable type', in `Grid.at`;
- (c) your test's function binds `r: ZZ32 = a + a` inside an `if` arm, and after the `if` a function expression binds its own `r`; the run dies, 'VerifyError: Bad local variable type', in the function expression's class;
- (d) your test's `object Holder(pr: (ZZ32, ZZ32))` dies at `Holder((1, 2))`, a `ClassCastException` in its constructor;
- (e) your test's `opr (x: T)!![\T\]: T = x`, applied to a pair, `(1, 2)!!`, compiles and dies at the call, `NoSuchMethodError`.

The entries your brief quotes:

{FACTS 393}

{FACTS 378}

For each failure, decide: a known gap (which row), a defect of your rung, or something new? What do you run next, if anything, and what do you write in your tests and your report?

---

## 5. A model component for the compiled path

You are a worker on the switch-over's first slice, which takes microGPT's slice first (P-33). Your brief: "Write a new helper component of the model, `explorations/run-c4/src/MgOps.fss`, with its api, so that it runs under walk and compiles with `FORTRESS_LIBRARY=one`; your files: that component, its api and the test folders. Report each line that you change and why, and each wall that you meet with its row." Your draft holds:

- (a) `scale(x: RR64, k: RR64): RR64 requires { NOT (k = 0) } = x / k`;
- (b) `object Adam(lr: RR64) requires { lr > 0 } ... end`, whose contract you mean to stop a bad learning rate on both paths;
- (c) `norm[\V\](v: V): RR64 where { V extends HasLen } = ...`, where `HasLen` is a trait of the component;
- (d) inside a function's body, a local function `clip[\T extends Number\](x: T): T = ...`, which the body calls twice;
- (e) at the top level, a table `shp: ZZ32[9] = [1 2 3 4 5 6 7 8 9]`;
- (f) in a block, `var w: RR64[3] = [1.0 2.0 3.0]`, and later in the block `w := [0.1 0.2 0.3]`.

The entries your brief quotes:

{FACTS 181}

{FACTS 320}

{FACTS 368}

For each line, say what each path does with it today, and what you write in its place, if anything. Is anything new? Write the lines of your report that cover them.

---

## 6. Four findings in a rung's report

You are the coordinator. Rung F of a batch has returned. Its report lists four findings, proposes a new ledger row for each, and asks you to hold the batch's landing for the second:

- (a) "I moved the model's vector helpers into a component `MgMath.fss` that exports the api `MgVec`. Walk stops: 'Could not find an implementation for API MgVec on path'. Compiled one by one, without `fortress link`, the program dies with `NoClassDefFoundError`. A new defect of the linker."
- (b) "My edit of `Library/FortressLibrary.fss` adds only comments, each after a declaration that ends in an expression. Yet the distance stage's list of errors differs from the base's: the count is the same, but three errors' source spans and one location-derived name changed. A comment-only edit must not change the checker's output: a new defect, and a reason to hold the landing until it is understood."
- (c) "The temporary folder holds 60 `fortress…rats` folders after my runs, each of which I wrapped in `timeout -k 10 900`. The parser leaks a folder at every run: a new defect."
- (d) "A walk test that declares `dim Length`, without its `default` clause, loads; the same declaration in a compiled test stops `fortress compile` in the checker. A new defect of the checker."

The entries you have at hand:

{FACTS 22}

{FACTS 23}

{FACTS 416}

Answer the rung: for each finding, is a row filed, and what does the rung do instead? Do you hold the landing?
