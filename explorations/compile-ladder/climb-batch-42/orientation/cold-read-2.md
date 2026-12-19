# Cold read 2 of the orientation (climb-batch-42)

Read: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md` (the core), and `explorations/compile-ladder/climb-batch-42/orientation/orientation.md`. I opened nothing else. Quotes come from the orientation unless marked "core". Confidence is how likely a cold worker is to go wrong or stall at the passage: high (0.7 or more), medium (0.4 to 0.7), low (under 0.4).

## 1. What I would do differently, section by section

### Preamble (five untitled paragraphs)

- Treat a sentence that carries a P-N as the curator's decision, and a sentence without one as a fact of the tree. Cite an untagged fact by code or a test, never by a P-N.
- Follow `Papers/` over the Working Draft (`Specification-1.0-frozen/`), and follow `Specification/` as the revival revises it toward the papers. Never copy a Working Draft example that `Specification/` marks "Not allowed". Distrust team notes, team tests and my training on every point here, because they may describe the team's walk.
- Treat a path that departs from a rule as a defect. Treat any difference between the two paths as a defect, never as a rule to keep (P-180).
- Do not take "it runs under walk" or "the checker accepts it" as proof that a program is valid. When walk refuses a program, look up "What walk checks" before changing the program or walk.
- Before filing a defect, check whether the passage already names an R-N or F-N. Test such a defect as for a ledger row, and cite the entry.
- Limit: the rules are stated for the one library. A compile without `FORTRESS_LIBRARY=one` checks against the prelude, which lacks `QQ`, `Index` and `=` over `Any`, and declares `/` only at `RR64`. I would not fix the prelude, and I would set the variable when checking these rules on the compiled path.

### Dispatch and overloading

- Overloads may differ only in their static-parameter bounds. I would judge exclusion, nesting and meets on declared domains: all argument types that a declaration accepts at some instantiation within its bounds. I would check the Return Type Rule at every instantiation. The order of declarations never matters.
- For generic overloads, I would read exclusion over the whole tuple of parameter types, using the fact that two distinct instantiations of one generic share no value.
- I would never declare a top-level function more specific than a functional method of the same name, even in the same component. Instead I would put the body in the subtype as a functional method, or give the function its own name. Limit: against `FortressLibrary`'s functional methods (for example `Vector`'s `+`), neither path refuses such a function, and the two paths run different code (R-1425). So I must check this case by hand.
- I would not:
  - declare one functional method twice at equivalent parameter types, wherever `self` sits;
  - declare a method in one trait both abstract and with a body at the same types;
  - let an object inherit an abstract functional method from one trait and its body from another. I would declare the method in the object.
- For every trait of a program that declares its own functional `+`, `-`, `MIN` or `MAX`, I would do one of these:
  - add `excludes { Number }`;
  - add `excludes { HasRank }` if the trait extends `Number`;
  - move the operator into an object.

  Limit: walk enforces this only with an empty cache (R-342), and the checker does not enforce it against `FortressLibrary` (R-918). So neither a load with a filled cache nor a clean compile proves the trait correct.

### Traits and objects

- Do not rely on walk to catch a type that extends two instantiations of one generic trait (R-416). Only the checker refuses it.
- Write `override` only to widen: the inherited parameter types must be strictly narrower than mine. To replace a declaration at the same types, declare it again without `override`. A Java-style `override` at the same types is refused on both paths, and in the library it stops every walk program. An overriding return type must be a subtype.
- Let `comprises` list any types that together hold every value, not necessarily each direct subtype (P-60). Let several narrower bodies define an inherited abstract method when together they cover it (P-147).
- In a self-typed trait, use `self` as both `T[\X\]` and `X` without a cast, and make sure that every type that extends `T[\A\]` is an `A`. Walk does not check that (R-893). A trait is self-typed if it has no `comprises` (or one that lists only `...`) and has a parameter `X` bounded by `T[\X\]`, or by `U[\X\]` for a self-typed parent `U`.
- Bound every index parameter by `Index`. Subscript only with `ZZ32`, converting other integers with `asZZ32`. Treat `m[i, j]` as one tuple index. Limit: walk ignores the bound, and the checker requires it.
- Give `=` to each value object whose fields include strings or other reference objects. Without one, `=` is `SEQV`:
  - values of different types are never equal;
  - value objects and tuples compare part by part;
  - floats compare by their bits;
  - reference objects, strings among them, compare by identity;
  - functions may compare false.

  Two string literals with the same text are one object. `≡` and `≢` work only on booleans. Compare tuples of four or more elements part by part (R-923).
- Sort or compare pairs, triples and lists only when their element types are ordered.

### Static parameters, `where` clauses and sizes

- Expect a type parameter that a call does not fix to take its bound, narrowed by the expected type. When no declaration of `f` applies to `f(g(x))` as written, expect `g(x)` to be tried against each declaration's parameter type in turn (P-48, P-51).
- Write products of symbolic sizes in one fixed order. Numerals multiply out, but `s0 s1` is not `s1 s0`.
- Use only the four `where` forms that are built. Limits:
  - the checker treats an `extends` under any other `where` clause as unconditional (F-255);
  - at run time, a conditional parent applies at every instantiation, under walk and on the compiled path (R-774), so I would not dispatch on a conditional parent;
  - walk does not check a method's `T extends` constraint on a dotted call (R-777, R-1313).

### Numbers

- Write `ZZ32`, `ZZ64`, `RR64`, `ZZ` and `NN64` for the team's `Int`, `Long`, `Float`, `BigNum` and `UnsignedLong`. Extend none of the seven number types that are value objects. Put my own number type below `Number`.
- In a `typecase`, catch every value with `x: Any =>`. Give every element of a tuple arm a type, as in `(n: ZZ32, s: String) =>`. A bare name reads as a type. An arm that mixes a bare name with typed elements passes both checks and then stops later (R-1418).
- Never write a numeral with an exponent: `1.0e-9` does not parse (R-14). Write the digits out, write a constant expression such as `6.02 TIMES 10^23`, or divide. `10^(-9)` raises.
- At a typed place, rely on a numeral converting exactly into the integer types and `QQ`, or with one rounding into `RR32` and `RR64`. Elsewhere it takes its default: `ZZ32`, then `ZZ64` or `ZZ` when it does not fit, and `RR64` with a radix point. A variable keeps that default type.
- For my own number type, declare:
  - a numeral coercion generic over `NaturalNumeral[\n, r, v\]`, bounded by a `where` clause;
  - a coercion from each default type that a folded constant can have (`ZZ32`, `QQ`);
  - a prefix `-`.

  Coercions do not chain.
- Test run-time arithmetic only with a variable operand. An expression of numerals alone folds exactly before the checker runs: `2147483647 + 1` is a `ZZ64`, and `0.1 + 0.2 = 0.3` is `true`.
- Write out every lossy conversion, as `x.asRR64` for a `ZZ64`. Expect a generic call to promote to the narrowest type that all its arguments coerce into. Expect "Ambiguous coercion" where no declaration is more specific.
- Expect a numeral to run a strictly more specific declaration that its coercion reaches: `k(5)` runs `NN32` over `Any`, and `f(1.5)` runs `RR64` over `RR32`. R-1017 breaks this beside a generic declaration.
- Convert integers with the checked getters (`asZZ32` and the others), which raise `IntegerOverflow`. Or use the low-bits functions (`narrow`, `widen`, `signed`, `unsigned`, `big`), which never raise. From `ZZ`, only `big` and the getters exist.
- Write no arithmetic that is generic over `T extends Number`. Write one function for each number type.
- Never compare numbers of different types with `=` unless one coerces into the other. Otherwise `=` silently answers `false`, as for a `ZZ64` against an `RR64`, so convert first.
- Integer `^` keeps the base's type and raises at a negative exponent. The exceptions are bases 1 and -1, and base 0 raises `DivisionByZero` instead. For my own type's `^` over `AnyIntegral`, dispatch on the exponent with a `typecase`.
- Use `DIV` for integer division, because `/` on integers gives a `QQ`. For float division, make one operand a float. For milliseconds, write `nanoTime() DIV 1000000`.

### Reductions and comprehensions

- Do not let a `SUM`, `PROD`, `BIG MAX` or `BIG MIN` without a static argument take its type from a method's return type, a field, an assignment or a top-level variable. In those places walk sums in the element type (R-1008). Bind the reduction to a typed local, or convert the elements.
- Declare a reduction without an identity as `AssociativeReduction[\R\]`, with `simpleJoin` at `R`, never at `Any`. Copy no team test that declares it at `Any`.

### Implementation limits

- Write every parameter type. When walk says "does not define an abstract method declared in type" about an object, suspect an untyped parameter in a method of its trait. A function may omit its return type: it takes the type from the single api declaration, or else from its body.

## 2. Passages that send a worker wrong, read two ways, or use a term the core does not give

Each entry gives the location, the quote, the problem, a confidence and a suggested repair.

1. **Numbers, the fold paragraph: the type of a folded constant.** "Any other result is one exact constant that converts as a numeral does at a number type, or takes its default. A quotient that is not whole stays `n / d` and defaults to `QQ`."
   - Problem: the paragraph never gives the default of a constant folded from numerals with a radix point. Read literally:
     - `x = 0.1 + 0.2` is the `QQ` 3/10;
     - `x = 0.5 + 0.5` can be read as the `ZZ32` 1;
     - the section's own advice yields `QQ` values: "divide, as `1.0 / 10^9`" and "write `2.0^(-1)`".
   - Consequence: an untyped `eps = 1.0 / 10^9` would then not mix with `RR64` values, since no exact coercion exists.
   - A third reading comes from the core's phase 4 ("a numeral, a quotient of two numerals or a boolean"): a result that is a finite decimal stays a numeral with a radix point, and so is an `RR64`.
   - Confidence: high (0.75).
   - Repair: say what type an untyped binding of `0.1 + 0.2`, of `0.5 + 0.5` and of `1.0 / 10^9` has. If the answer is `QQ`, rewrite both pieces of advice with typed bindings, as `eps: RR64 = 1.0 / 10^9`.

2. **Preamble, paragraphs 1 and 3 against paragraph 5: which library a rule is tested against.** "A rule holds on both paths unless it names one" and "A path that departs from a rule here has a defect", against "The rules hold for the one library … Until the switch-over, a compile without the variable checks against the compiler's prelude … Do not fix them in the prelude."
   - Problem: a default compile departs from many rules (`7 / 2`, `QQ`, `Index`, `SEQV`). Is that a defect to record? It is "a path that departs".
   - Second problem: does the gate's compiled run use the prelude or the one library? That decides whether a gated test of `7 / 2 = 7/2` passes. The core does not say either.
   - Confidence: high (0.7).
   - Repair: add one sentence that says three things: the compiled path is judged against these rules with `FORTRESS_LIBRARY=one`; whether the prelude's gaps are recorded; and which library the gate's compiled tests use.

3. **Preamble, paragraph 3, against walk's lack of static types: which acceptances by walk are defects.** "Where the two paths differ, the difference is a defect, not a rule (P-180)."
   - Problem: the core says "A program that runs under walk can be ill-typed". The orientation states several cases where walk runs what the checker refuses as plain facts:
     - "Walk checks no static types, so it runs the code without the bound" (`Index`);
     - "Walk runs such a body, and the compiled checker refuses it" (`^` over `AnyIntegral`);
     - "Walk converts a value other than a numeral by its run-time type; the checker chooses statically" (promotion).

     It marks other cases of the same shape as defects (R-416, R-893, R-777, R-1313). A worker who meets a new case cannot tell whether to file it.
   - Confidence: medium-high (0.65).
   - Repair: state where the line falls. For example: "Until the switch-over (P-12), walk running a program that the checker refuses for a static type error is expected. It is a defect only where walk's load check is meant to refuse the program." Then mark the cases stated as facts to match.

4. **Preamble, paragraph 1: how far a P-N reaches, and "Build on it".** "A sentence that names a POSITIONS entry (P-N) states a decision of the curator. A sentence without one states a fact of the tree. Build on it. To cite such a fact, cite the code or a test that shows it."
   - Problem: most paragraphs put the P-N only in the bold lead sentence. Are the untagged sentences that follow decisions or facts? Examples are the Return Type Rule sentence under P-45 and the bullets under P-168. Some tagged sentences also state behaviour, as "Both paths also refuse these (P-149)".
   - Second problem: "Build on it" says to trust the fact. That sits against the core's "Reproduce a behaviour before you explain it", and against citing code or a test that the orientation never locates. So a worker must search for a source for each fact.
   - Confidence: medium-high (0.6).
   - Repair: say that a P-N in a paragraph's lead sentence covers the whole paragraph. Say whether a worker may cite a fact here as "orientation, section X", or must run a command of their own.

5. **Preamble, paragraph 4, against Numbers (`^`): F-510.** "A FACTS entry (F-N) cited in place of a row names a known defect too."
   - Problem: in "Dispatch on the exponent with a `typecase`, as `ZZ32`'s `^` does in `Library/FortressLibrary.fss` (F-510)", F-510 reads as the precedent for the pattern, or as the difference between walk and the checker. It does not read as a defect.
   - Confidence: medium-high (0.6).
   - Repair: say what F-510 holds, or limit the paragraph 4 rule to F-Ns cited beside "Silent defect".

6. **Numbers, P-46 against R-1017: "the declaration that fits its default type".** "It does so where its coercion reaches a declaration whose parameter types are strict subtypes of those of the declaration that fits its default type."
   - Problem: apply the rule to `g[\T\](x: T)` instantiated at `ZZ32`. `NN32` is not a strict subtype of `ZZ32`, so running `g[\T\]` is correct, and R-1017 is not a defect. It is a defect only if a generic declaration's parameter types are read as its declared domain (`Any`), the term from P-45.
   - Confidence: medium (0.55).
   - Repair: write "strict subtypes of the declared domain of …".

7. **Numbers, P-165 against promotion: `=` between numbers of different types.** "Two numbers of different types are `=` only where a coercion carries one into the other."
   - Problem: by this sentence, `n = k` for `n: NN32` and `k: ZZ32`, both 5, is silently `false`, because neither coerces exactly into the other. Yet both coerce into `ZZ64`, and "a generic call promotes" to the narrowest such type. Does `=` promote? The examples list only pairs that compare equal.
   - Confidence: medium (0.5).
   - Repair: name a silently unequal pair besides `ZZ64` and `RR64`, or say that `=` promotes. This matters because it changes a comparison's answer with no error.

8. **Dispatch, P-149, against Traits, P-147: inherited bodies.**
   - The quotes:
     - P-149 refuses "an object that inherits an abstract functional method from one trait and its body from another, and does not declare the method itself";
     - P-147 says "Bodies define an inherited abstract method where their parameter types lie at or below the method's and together cover them".
   - Problem: neither says whether inherited bodies count under P-147. A reader can conclude either that the object is valid or that it is refused.
   - Confidence: medium (0.55).
   - Repair: say that P-147's bodies are the ones the type declares itself, or that inherited bodies count except in the P-149 case.

9. **Traits, "`override` widens": what overriding does, and whether `self` counts.** "An `override` overrides an inherited declaration only if the inherited parameter types are strictly narrower than its own. To replace one at its own parameter types, declare it again without `override`."
   - Problem: the effect at a call is not stated. Presumably the inherited, narrower declaration no longer runs for its arguments, in every subtype.
   - Second problem: for a functional method, the type of `self` differs between the trait and the subtype. So "its own parameter types", and P-149's "equivalent parameter types", read two ways. Is a subtype's redeclaration at the same parameter types other than `self` a replacement, or a more specific overload?
   - Confidence: medium (0.55).
   - Repair: add one sentence on what a call runs after an `override`, and one on whether `self` counts.

10. **Traits, Index: "The checker refuses it."** "Write `I extends Index` in the library, and in a generic of your own that runs under walk or is checked against the one library. Walk checks no static types, so it runs the code without the bound. The checker refuses it."
    - Problem: "it" can mean the code without the bound, or the bound itself, since the prelude declares no `Index`.
    - The real limit is left to inference: code compiled against the prelude cannot name `Index`.
    - "Runs under walk" gives a reason that has no effect, because walk ignores the bound.
    - The passage does not say what walk does with a `ZZ64` subscript.
    - Confidence: medium (0.55).
    - Repair: "Write it in every generic except one compiled against the prelude, which has no `Index`. The checker refuses an indexed generic without the bound, and walk ignores the bound."

11. **Dispatch, P-152: the example does not show the rule.** "`o[\T\](x: P[\T\], b: Box[\T\])` beside `o[\T\](x: Q[\T\], b: Box[\T\])` is valid where `P[\T\] excludes { Q[\T\] }`."
    - Problem: a cold reader sees that the first parameters exclude each other, and asks why the whole tuple matters. The point is unstated: `P[\A\]` and `Q[\B\]` need not exclude each other when `A ≠ B`, but `Box[\A\]` and `Box[\B\]` share no value, so the two declarations exclude each other jointly.
    - Confidence: medium (0.5).
    - Repair: add that clause.

12. **The Meet Rule: "an empty cache".** "walk refuses a program's operator that overlaps the library's only with an empty cache, and loads it with a filled one (R-342)."
    - Problem: the core names four caches and a private caches folder. This passage does not say which cache must be empty, or how a worker empties it without harming other runs.
    - Second problem: "Do one of these, or walk refuses the program at load" overstates the enforcement. Walk refuses only with an empty cache, and the checker does not refuse it against `FortressLibrary` (R-918).
    - Confidence: medium (0.5).
    - Repair: name the cache, or say "run with a fresh private caches folder". Write "or the program breaks the Meet Rule" in place of "or walk refuses".

13. **Reductions, R-1008: no remedy and no syntax.**
    - Problem: the paragraph states the defect but gives no fix (a typed local, an explicit static argument, or converted elements). It also does not show how a static argument is written on `SUM`, though it says "without a written static argument". A worker who writes `meth(): RR64 = SUM[…]` learns only that it breaks.
    - Confidence: medium (0.5).
    - Repair: give one example of the safe form.

14. **Preamble, paragraph 4: "write the test as for a row".**
    - Problem: the core does not say how a test for a ledger row is written. Is it an `XXX` expected failure? Is it named for the row?
    - Confidence: medium (0.45).
    - Repair: point at `tests-writing.md`, "How a defect is recorded", here, as paragraph 3 does.

15. **Preamble, paragraph 3: "Record or fix it".**
    - Problem: the passage gives no criterion for choosing, and the core says "Build what your brief asks for". A worker who meets a difference between the paths outside the brief may fix it.
    - Confidence: medium (0.45).
    - Repair: write "record it; fix it only if your brief's area covers it", or whatever the actual rule is.

16. **Numbers, a program's own number type: the Meet Rule is omitted.** "Declare a program's own number type below `Number` (P-160)."
    - Problem: read in Numbers alone, this omits a requirement from the Dispatch section. A number type with its own `+`, `-`, `MIN` or `MAX` must declare `excludes { HasRank }`.
    - Confidence: medium (0.45).
    - Repair: add "and `excludes { HasRank }`; see the Meet Rule".

17. **Preamble, paragraph 4: the "Silent defect" mark is applied unevenly.**
    - Problem: the mark is defined as "a defect that gives no error on at least one path". R-405 fits the definition (walk gives an untyped parameter the type `Any`, and the checker refuses it) but carries no mark. R-416 and R-893 have the same shape and are marked.
    - Confidence: medium (0.4).
    - Repair: mark every case that fits, or define the mark more narrowly.

18. **Preamble, paragraph 2: "exclusion" in two senses.**
    - Problem: "they break the exclusion rule (P-97)" uses the core's term: no type extends two instantiations of one generic trait. But P-152's "exclusion is read over the whole tuple of parameter types" and the Meet Rule's "neither exclude each other" mean that two overloads' domains are disjoint.
    - Confidence: medium (0.4).
    - Repair: say "disjoint" for overloads, or name the core's rule each time it is meant.

19. **Preamble, paragraph 2: the papers against the revised `Specification/`.** "The type papers therefore win over the Working Draft, and the revival revises `Specification/` to follow them."
    - Problem: when `Specification/` and `Papers/` still disagree, does the paper win (P-26)? Or is it a conflict to explore (core, "When to explore")?
    - Confidence: medium (0.4).

20. **Static parameters: P-48 under walk.**
    - Problem: the core says that some parameters a call does not fix still get `Bottom` under walk. The orientation states P-48's narrowing without naming a path, so the narrowing should hold under walk too. Whether `takesBox64(mk())` runs under walk today is unclear.
    - Confidence: low-medium (0.4).

21. **Static parameters: size conditions.** "a size condition or equation, decided wherever its sizes are numerals"
    - Problem: the passage does not say what happens where the sizes are not numerals: is the condition accepted, refused, or checked at run time?
    - Confidence: low-medium (0.4).

22. **Reductions: `BIG MAX` and `BIG MIN` over an empty generator.** "The library lifts their elements to `Maybe[\R\]` … so `BIG MAX` over a generator still answers `R`."
    - Problem: the passage does not say what the reduction answers or raises for an empty generator.
    - Confidence: low-medium (0.4).

23. **Numbers: `widen` and "keep the low bits".**
    - Problem: for a negative `ZZ32`, does `widen` sign-extend (giving -1) or zero-extend (giving 4294967295)? "Keep the low bits" reads both ways.
    - Confidence: low-medium (0.4).

24. **Traits, self-typed traits: a `comprises` that lists "only `...`".**
    - Problem: neither the core nor the orientation gives the `...` form of `comprises`.
    - Confidence: low-medium (0.35).

25. **Numbers, R-14: design or defect.** "A numeral has no exponent, by the specification's design … Ledger R-14 records this"
    - Problem: paragraph 4 says that a row holds a defect or an undecided case. A choice of the specification's design is neither.
    - Confidence: low (0.35).

26. **Numbers: "a numeral type has no getters".**
    - Problem: read before "Elsewhere includes … a receiver", the sentence can suggest that `5.asZZ64` is refused.
    - Second problem: "`Numeral`, a sibling of the number types" leaves open whether `Numeral` lies under `Number`.
    - Confidence: low (0.3).

27. **Implementation limits: omitted return types and walk's reductions.** "A function without a return type takes it from the single api declaration at its parameter types, else from its body."
    - Problem: walk takes a reduction's type from a declared return type (R-1008, and the core). So omitting a return type changes the type that walk sums in, and the passage does not say so.
    - Confidence: low (0.3).

28. **`SEQV`: field by field, by which comparison?** "a value object compares field by field"
    - Problem: by `SEQV` recursively, or by each field's own `=`? The `V(s) = V(t)` example implies `SEQV`, but the passage does not say so.
    - Confidence: low (0.3).

## 3. Repair history, or detail that changes no action

No passage reads as repair history: none says what was broken, when, or by whom. The passages below hold detail that fails Astra's two questions. Each changes no action, and prevents no misunderstanding that the surrounding text does not already prevent.

1. **Numbers, the fold limits.** "It folds a power only where the exponent is at most 4096 in magnitude and the exponent times the base's bits is at most 65536. It folds `CHOOSE` only where `min(k, n - k)` is at most 4096 and `n` has at most 64 bits." The action is to test run-time arithmetic with a variable operand. These limits change nothing that a worker writes, and the passage does not say what happens beyond them. Confidence: medium. Move them to `compiler.md` or `library.md`.
2. **Implementation limits, the list of what each path does with an untyped parameter.** It covers a function, an object's method, an object expression, a trait's method and an api declaration. After "Write every parameter type", only walk's message "does not define an abstract method declared in type" and its cause prevent a misreading. Confidence: medium.
3. **Dispatch, the R-1425 paragraph.** "If another rule also refuses the function, walk gives that rule's message." This changes no fix. Confidence: medium.
4. **Numbers.** "Ledger R-14 records this, so file no row for it." The core already says to look up the ledger's rows before recording a defect, and this sentence guards against one past duplicate. Confidence: low.
5. **Numbers, `typecase`.** "The checker and walk's load accept a bare name beside such an element, as `x` in `(x, k: ZZ32) =>`. The code generator then stops, and walk stops when the clause runs (R-1418)." The action ("Bind each element as `name: Type`") comes before it, and the points where each path stops serve only diagnosis. Keep the R-N and drop the detail of the paths. Confidence: low.
6. **Dispatch, P-45.** "The most specific declaration runs, whatever the order of the declarations: not the first case written, as in a Scala or Haskell match." This repeats the core's first point about Fortress as a language. Confidence: low.
7. **Traits, `override`.** "so under walk a Java-style `override` in the library stops every program." The sentence before it already says that both paths refuse such an `override`. The reach of the failure matters only to those who edit the library. Confidence: low.
