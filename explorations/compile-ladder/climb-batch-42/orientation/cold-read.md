# Cold read of the orientation (climb-batch-42)

Reader: a new worker with `CLAUDE.md` and the `fortress-repo` core (`.claude/skills/fortress-repo/SKILL.md`) only. File read: `explorations/compile-ladder/climb-batch-42/orientation/orientation.md` ("What the revival changed in the team's Fortress"). No other file was opened. Line numbers are that file's.

## 1. What I would do differently, section by section

### Opening (lines 3-11)

Rules I take away:
- Sentences that name a P-N are the curator's decisions. Sentences without one are facts of the tree. I cite those by code or a test, never by a P-N.
- The type papers win over the Working Draft (`Specification-1.0-frozen/`) (P-26). I do not copy an example that `Specification/` marks "Not allowed". I distrust team notes, team tests and my training about the team's walk.
- A path that breaks a rule here has a defect. So does any difference between the paths (P-180). I record or fix it as `tests-writing.md` says. A case that neither a rule here nor the record settles, I explore.
- One path accepting a program does not prove it valid. Walk's load check also refuses some valid programs. Before I change a program or walk over a refusal, I look it up in `interpreter.md`, "What walk checks".
- An R-N or an F-N names a known defect. I test it like a row and cite the entry.
- To test these rules on the compiled path, I compile with `FORTRESS_LIBRARY=one`. Without it, the prelude has no `QQ`, no `Index` and no `=` over `Any`, and `/` only at `RR64`. Those failures are not new defects. I do not fix the prelude.

Limits: the opening does not say whether walk running a program that the checker refuses counts as a difference between the paths (finding 2.1).

### Dispatch and overloading (lines 13-32)

- Overloads may differ only in their static-parameter bounds. I check exclusion, specificity and the meet over declared domains, and the Return Type Rule at every instantiation. Declaration order never matters.
- For generic overloads, exclusion is read over the whole tuple of parameters. Two instantiations of one generic type share no value.
- I never declare a top-level function more specific than a functional method of the same name, even in one component. For example, no top-level `opr +(a: V, b: V)` when V is below a trait with a functional `+`. I put the body in V as a functional method, or rename the function. This matters most against `FortressLibrary`'s methods, such as `Vector`'s `+`. There, neither path complains, and the two paths run different code (R-1425).
- A trait must not declare a method both abstract and with a body at the same parameter types. An object that gets an abstract method from one trait and its body from another must declare the method itself (P-149).
- A trait of mine with its own functional `+`, `-`, `MIN` or `MAX` needs one of three things: `excludes { Number }`; `excludes { HasRank }` if it extends `Number`; or the operator declared in an object. Otherwise walk refuses it at load with "fails the Meet Rule".
- I test that refusal with an empty cache (R-342). I do not count on the checker to catch an overlap with a library operator (R-918).

Limits:
- Walk refuses the top-level function at load only beside a trait of the same component. The section does not say what happens beside a component that is imported but is not `FortressLibrary`.

### Traits and objects (lines 34-60)

- I check exclusion with the compiled checker. Walk runs a type that extends two instantiations of one generic trait (R-416).
- I write `override` only when I widen the parameter types. To replace a method at the same types, I declare it again without `override`. The overriding return type must be a subtype. A Java-style `override` in the library stops every program under walk.
- A `comprises` clause need not list every direct subtype (P-60). Several narrower bodies can define an inherited abstract method if together they cover its parameter types (P-147).
- In a self-typed trait, I use `self` as the parameter `X` without a cast (P-146). An object that extends `T[\A\]` must itself be an `A`. Walk does not catch this (R-893).
- I bound every index parameter with `I extends Index`, in the library and in my own generics, but not in code checked against the prelude (P-156). I index only with `ZZ32`. A tuple of indices is one `Index`.
- A value object of mine with no `=` compares by `SEQV` (P-168). Its string fields then compare by identity, so I give it an `=` or compare the parts.
- I use `≣`/`SEQV`/`===` for identity, and `≡` only on booleans. Two literal strings with the same text are one object (P-171).
- I never compare tuples of four or more elements that hold strings with `=` (R-923).
- Pairs, triples and lists are ordered only where their element types are (P-154).

Limits:
- The section does not say how far "duplicates" reaches (2.5).
- It does not say whether walk accepts a `ZZ64` index at run time.

### Static parameters, `where` clauses and sizes (lines 62-79)

- A type parameter that a call does not fix takes its bound, narrowed by the expected type (P-48). In an argument position, the narrowing applies only when no declaration fits as written. Then each declaration's parameter type is tried in turn (P-51).
- I write symbolic size products in one order: `s0 s1` is not `s1 s0`. Numeral sizes multiply.
- I use only the four `where` forms that are built.
- For a conditional extension, only the checker applies the condition. At run time both paths treat the extension as unconditional (R-774), so I never rely on dispatch to tell instantiations apart by it.
- The checker reads any other `where` on an `extends` as unconditional (F-255).
- Walk does not enforce a method's `T extends ...` constraint on a dotted call (R-777, R-1313).

Limits:
- The section does not say whether walk narrows by the expected type (2.6).
- It does not say what happens to a size condition whose sizes are not numerals.

### Numbers (lines 81-113)

Number types:
- I declare my own number types below `Number` and never extend the seven value-object number types.
- I write `ZZ32`, `ZZ64`, `RR64`, `ZZ` and `NN64` for the team's `Int`, `Long`, `Float`, `BigNum` and `UnsignedLong`.

`typecase`:
- I write the catch-all arm as `x: Any =>`.
- In a tuple arm, I bind every element as `name: Type`. I never mix a bare name with a typed element in one arm: that passes the checker and fails later (R-1418).

Numerals:
- Numerals have no exponent, and R-14 already records this. I write the digits out, or a constant expression, and divide for a negative power. `10^(-9)` raises an error.
- At a typed place, a numeral converts exactly, with one rounding into a float type. Out of range, the checker refuses it statically, and walk refuses it when the place runs.
- Elsewhere a numeral takes its default: `ZZ32`, then `ZZ64` or `ZZ`, and `RR64` with a radix point. The default stays the value's type: for `x = 0.1`, `q: QQ = x` is refused.
- A numeral can run a more specific overload that its coercion reaches: `k(5)` runs `k(x: NN32)`. `1.5` never reaches `RR32`. I do not rely on `g(5)` choosing between a generic and an `NN32` overload (R-1017).

My own number type:
- It needs a numeral coercion, `coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\])`, to take numerals.
- It needs a coercion from `ZZ32`, and one from `QQ`, to take folded constants.
- A negative numeral needs its prefix `-`.

Folding:
- A test of run-time arithmetic always has a variable operand, because numerals alone fold exactly. `2147483647 + 1` is a `ZZ64`. `0.1 + 0.2 = 0.3` is `true`.

Conversions:
- A lossy conversion is written out, for example `x.asRR64` for a `ZZ64`.
- A generic call promotes to the narrowest type that all arguments coerce into.
- "Ambiguous coercion" means several overloads apply only by coercion.
- Integer-to-integer conversion is checked with `asZZ32`, `asZZ64`, `asNN32`, `asNN64` and `asZZ`. For the low bits, I use `narrow`, `widen`, `signed`, `unsigned` and `big`. From a `ZZ`, I write `z.asZZ32`.

Generic code and `=`:
- I write no generic arithmetic over `T extends Number`. I declare one copy per number type.
- `=` between different number types works only through a coercion. `ZZ64 = RR64` is silently `false`.

Powers and division:
- `^` answers its base's type. A negative exponent raises unless the base is 1 or -1. For a fraction, I use a float or rational base.
- In my own `^` over `AnyIntegral`, I dispatch on the exponent with a `typecase`.
- `/` on two integers gives a `QQ`. I use `DIV` to truncate, make one operand a float to get a float, and write `nanoTime() DIV 1000000` for milliseconds.

Limits: the default type of a folded constant built from radix-point numerals is unclear (2.2), and so is the treatment of `-3` (2.7).

### Reductions and comprehensions (lines 115-119)

- I give every `SUM`, `PROD`, `BIG MAX` or `BIG MIN` a type that walk sees. That means a local variable's declared type, or a function's declared return type, or a written static argument. I do not leave it at a method's return, a field or an assignment: there, walk overflows while the compiled path sums in the wider type (R-1008).
- A reduction of my own without an identity extends `AssociativeReduction[\R\]`, with `simpleJoin` at `R`, never at `Any`. I do not copy the team's tests here.

Limits:
- The section does not give the syntax of a written static argument (2.10).
- It does not say what `BIG MAX` over an empty generator answers.

### Implementation limits (lines 121-123)

- I write every parameter type, in functions, methods and object expressions.
- Walk's 'does not define an abstract method declared in type' can come from an untyped parameter of a trait method.
- I may omit a return type: it comes from the single api declaration at those parameter types, or else from the body.

Limits: omitting a return type can change walk's typing of a reduction in that function (2.15).

## 2. Passages that would send a worker wrong, read two ways, or use a term the core does not give

2.1 **High.** Lines 3, 7 and 9: the section does not say which path differences are defects.
- Line 3: "A rule holds on both paths unless it names one."
- Line 7: "Where the two paths differ, the difference is a defect, not a rule (P-180)."
- Line 9: "Silent defect" means a defect that "gives no error on at least one path".
- The core: "A program that runs under walk can be ill-typed", because walk switches its type check off until the switch-over.

Several passages state that walk runs what the checker refuses, with no row and no "Silent defect" mark:
- line 49 (`Index` bound): "Walk checks no static types, so it runs the code without the bound. The checker refuses it.";
- line 99: "Walk converts a value other than a numeral by its run-time type; the checker chooses statically.";
- line 111 (`AnyIntegral`): "Walk runs such a body, and the compiled checker refuses it."

Passages of the same kind that are marked: line 36 (R-416), line 47 (R-893), line 79 (R-777, R-1313). A worker who meets a new case of walk running what the checker refuses cannot tell what it is. It could be a defect to record (by P-180 and line 9). Or it could be the expected result of walk's switched-off check (by the core). Line 3's "unless it names one" also lets a one-path sentence read as a rule for that path, which line 7 forbids.

2.2 **Medium-high.** Line 95, "Any other result is one exact constant that converts as a numeral does at a number type, or takes its default. A quotient that is not whole stays `n / d` and defaults to `QQ`," against line 91 (with a radix point, the default is `RR64`).

The default type of a folded constant built from radix-point numerals reads two ways. Is an untyped `eps = 1.0 / 10^9` an `RR64` or a `QQ`? Line 87 advises that form for a negative exponent. The same question applies to `x = 0.1 + 0.2`, to `2.0^(-1)` (line 111, "for a fraction"), and to `6.02 TIMES 10^23` (line 87), which folds to a whole number. Read literally, they are `QQ`, or `ZZ`. A worker following line 87 at an untyped binding would put exact rational arithmetic into float code without any error.

2.3 **Medium.** Line 9: "A FACTS entry (F-N) cited in place of a row names a known defect too." Line 111 cites F-510 after a pattern that it recommends: "Dispatch on the exponent with a `typecase`, as `ZZ32`'s `^` does ... (F-510)". F-510 could name a defect (walk runs the body) or the fact that the library's `^` dispatches that way. The citation reads both ways. Line 77's F-255 is clearly a defect.

2.4 **Medium.** Line 32: "walk refuses a program's operator that overlaps the library's only with an empty cache, and loads it with a filled one (R-342)."
- It does not say which cache: the program's `interpreter_cache` entry, the library's entries, or all of `default_repository/caches/`.
- It does not say what fills the cache, given that walk refuses the program when the cache is empty.

So lines 26-30's "or walk refuses the program at load" cannot be relied on, and a worker cannot tell how to make walk check the rule.

2.5 **Medium.** Line 21: "Two functional methods with equivalent parameter types are duplicates, wherever `self` stands." It does not say where the rule applies: in one declaration, in one type, or among the inherited declarations. Line 38 says "To replace one at its own parameter types, declare it again without `override`." That redeclaration has equivalent parameter types in a subtype, and a broad reading of line 21 calls it a duplicate. Line 24 refuses an object that gets an abstract method from one trait and its body from another. It does not say whether a trait in that position is refused too, or only its objects.

2.6 **Medium.** Line 64 (P-48, P-51) names no path, so by line 3 it holds on both. But walk has no static types. The core says walk uses declared types only for reductions and comprehensions, and that "Under walk, one whose bound names the parameter itself stays open". The passage does not say whether `takesBox64(mk())` instantiates at `ZZ64` under walk. If walk does not, is that a P-180 defect? The only pointer, to `compiler.md`, suggests that this is a rule of the checker.

2.7 **Medium-low.** Line 95 says the fold covers "the arithmetic operators". Line 97 says "A negated numeral, as `-3`, is the type's prefix `-` on the coercion's result for `3`." The passage does not say whether `-3` folds at a built-in type. Is `u: NN32 = -3` a numeral out of range that the checker refuses statically (line 89)? Or is it a run-time call of `NN32`'s prefix `-`?

2.8 **Medium-low.** Line 109: "Declare such a function once for each number type." The core says "The algebra is self-typed traits, such as `AdditiveGroup[\T\]` with `+`". A worker cannot tell whether a bound on an algebra trait, such as `T extends AdditiveGroup[\T\]`, replaces the copy per type. The section neither allows it nor forbids it. One worker could write eight copies where one bound would do. Another could write a bound that the number types do not satisfy.

2.9 **Low.** The core says "A wider type declares a `coerce` from each narrower one", and line 99 says "A type converts implicitly only where the conversion is exact." "Wider" is not defined. A worker could take `RR64` as wider than `ZZ64` and expect a coercion. Line 99's `x.asRR64` example and line 109's `ZZ64`-against-`RR64` sentence settle it only by example.

2.10 **Low-medium.** Line 117 blames the case "without a written static argument" but gives no form for a written static argument on `SUM`, and does not say to write one. The only fix that I can infer is to bind the reduction to a local variable with a declared type.

2.11 **Low.** Line 38: "An `override` in a trait also overrides in every type below it." It reads two ways. It could be ordinary inheritance, which changes nothing. Or it could mean that a type below may not keep or redeclare the narrower inherited method.

2.12 **Low.** Line 73: "a size condition or equation, decided wherever its sizes are numerals". The line does not say what happens when the sizes are not numerals: accepted unchecked, refused, or left to run time.

2.13 **Low.** Line 87: "by the specification's design ... Ledger R-14 records this". By line 9, a ledger row holds a defect or a case that no rule decides yet. A feature that is absent by design but has a row reads as both settled and open. The action (file no row) is clear. Whether a change that adds exponents would be welcome is not.

2.14 **Low.** Line 5 says the revival "revises `Specification/` to follow" the papers, in the present tense. The line does not say what wins where `Specification/` has not yet been revised and disagrees with `Papers/`. P-26 points to the papers. The core's "conflict" trigger says to explore.

2.15 **Low.** Line 123: "A function without a return type takes it from ... else from its body." The core says walk types a reduction by a function's declared return type. Read together, they mean that omitting a return type moves walk's reduction into the join or R-1008 cases. The passage gives no warning.

2.16 **Low.** Line 119: "a generic one fails at its first join". It is unclear whether this means a generic reduction that declares `simpleJoin` at `Any`, or any generic reduction without an identity. The library's `BIG MAX` is generic, which suggests the first.

2.17 **Low.** Line 17: the P-152 example looks valid under a pairwise reading too. The reader is not told that `P[\T\] excludes { Q[\T\] }` relates P and Q at the same `T` only. Without that, the reason for "the whole tuple" is not visible.

2.18 **Low.** Terms that the core does not give, used undefined or half-defined:
- "`Vector`" (line 19): which type it is;
- "`Maybe`" and "`AssociativeReduction`" (line 119);
- "receiver" (line 91);
- "empty cache" and "filled one" (line 32);
- "the team's walk" (line 5), against the revival's walk;
- "an `extends` entry under a `where` clause" (line 70): the passage does not show what the source looks like.

The terms "Meet Rule", "declared domain", "self-typed", "indexed type", "numeral coercion", "Silent defect", "Working Draft" and `HasRank` are defined where they are used.

## 3. Passages that hold repair history, or detail that changes no action and prevents no misunderstanding

No passage holds repair history. "Unlike in the Working Draft" (line 49) and "the team's `x =>`" (line 85) are contrasts with older sources that a worker will meet, so they prevent misreadings.

3.1 **Medium.** Line 95: the fold's numeric limits.
- "It folds a power only where the exponent is at most 4096 in magnitude and the exponent times the base's bits is at most 65536. It folds `CHOOSE` only where `min(k, n - k)` is at most 4096 and `n` has at most 64 bits."

These numbers change no action. The passage does not say what an unfolded power then does, which is the only thing that would change one: it presumably runs at its default type, with a possible overflow. Either state that consequence or cut the thresholds.

3.2 **Medium.** Line 123, after "Write every parameter type." The following sentences only describe what each path does with a parameter whose type is left out:
- "unless the exported api's declaration gives it. A trait's or object's method also takes it from the one inherited abstract method that it defines."
- "In an object's or object expression's method, walk gives an untyped parameter the abstract method's parameter type. The compiled checker refuses an object expression's untyped parameter, also where an inherited abstract method gives its type."

A worker who obeys the headline needs none of them. The sentence worth keeping is the diagnosis: walk's 'does not define an abstract method declared in type' can come from an untyped parameter of a trait method.

3.3 **Low** (borderline, probably keep). These sentences help a worker recognise or diagnose a failure but change no step:
- line 117: "Under walk, a field and an assignment overflow in the same way, and a top-level variable stops the load";
- line 83: the two quoted error messages for extending `ZZ32`;
- line 19: "If another rule also refuses the function, walk gives that rule's message."

3.4 **Low.** Line 95: "The string concatenation `||` of string literals folds too (P-171)." It changes an action only for a test of string identity. With line 58's "Two string literals of one text are one object", it implies that `"a" || "b"` is identical to `"ab"`, without saying so.
