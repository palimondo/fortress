# Cold read 2: the orientation of climb-batch-38c

Read: `CLAUDE.md`, the core (`.claude/skills/fortress-repo/SKILL.md`), and `explorations/compile-ladder/climb-batch-38c/orientation/orientation.md`, cited below as `o:LINE`. I opened nothing else, so each rule below is stated from these three files alone.

## 1. What I would do differently, section by section

### Preamble (o:3-11)

Rules I take from it:
- A rule holds on both paths unless it names one. A path that breaks a rule has a defect, and so does any difference between the two paths (P-180). I record or fix it as `tests-writing.md`, "How a defect is recorded", says.
- Which source wins: the team's later decision beats its earlier one (P-26), so `Papers/` beats the Working Draft (`Specification-1.0-frozen/`). I never copy a Working Draft example that `Specification/` marks "Not allowed" (P-97). I trust no team test, team note or my own training about how the team's walk behaved.
- Whether walk accepts or refuses a program proves nothing about whether it is valid. Before I change code just to get it past walk, I look the case up in `interpreter.md`, "What walk checks".
- A sentence that names a P-N is a curator decision. A sentence without one is a fact of the tree, and I do not cite it as a decision. A FACTS entry (F-N) cited in place of a ledger row names a known defect.
- These rules hold for the one library. To test them on the compiled path, I compile with `FORTRESS_LIBRARY=one`. A compile against the compiler's prelude lacks `QQ`, `Index`, `=` over `Any`, `/` except at `RR64`, and some conversions and powers. I never patch the prelude.

Limits: it does not say which wins between `Papers/` and the revised `Specification/`. It does not say what to cite for a sentence without a P-N. Its trigger for exploring ("no rule here") is narrower than the core's ("the record does not settle").

### Dispatch and overloading (o:13-30)

- Overloads may differ only in their static parameters (P-45). I apply the core's three overloading conditions (exclusion, strict specificity, a covering meet) and the Return Type Rule to declared domains. The most specific declaration runs whatever the order of the declarations, so I never rely on order.
- In one type, I never declare two functional methods with equivalent parameter types, wherever `self` stands. I never declare one method both abstract and with a body at the same types in one trait. If an object inherits an abstract functional method from one trait and its body from another, I declare the method in the object itself (P-149).
- If a program's trait declares its own functional `+`, `-`, `MIN` or `MAX`, I do one of three things: add `excludes { Number }`; add `excludes { HasRank }` if the trait extends `Number`; or declare the operator in an object. Otherwise walk refuses the program at load, "fails the Meet Rule" (P-160). A clean compile does not clear such a program (R-918).
- An abstract functional method such as `h(self)` in a trait, declared beside a top-level `h` whose parameter type does not exclude the trait, needs a declaration at their meet, or an exclusion.

Limit: I cannot act on P-152 (o:17) from this text alone.

### Traits and objects (o:32-58)

- I never write a type that extends two instantiations of one generic trait. Walk will not tell me if I do (R-416), so I check it with the compiled checker.
- I use `override` only to widen: the inherited parameter types must be strictly narrower than my own. To replace a method at the same parameter types, I declare it again without `override`. I never write a Java-style `override`; in the library, one stops every program under walk. The overriding return type must be a subtype.
- In a self-typed trait, I use `self` as an `X` with no cast. An object that extends `T[\A\]` must itself be an `A`. Walk does not check this (R-893).
- I bound every index parameter `I extends Index`. I index with `ZZ32`, the only integer type that is an `Index`, so I convert other integer types first. `m[i, j]` passes one tuple index.
- Equality:
  - For a value object without its own `=`, I declare an `=` or compare the parts, since strings computed apart are not `SEQV`.
  - I never use `≡`/`EQV` to compare non-booleans.
  - I compare tuples of four or more elements element by element (R-923).
  - I remember that two string literals of one text are one object, so a `SEQV` test on literals passes where the same test on computed strings would not.
- I compare pairs, triples and lists with `<` only where their element types are ordered.

Limits: P-60 and P-147 (o:38) are not stated fully enough to act on.

### Static parameters, `where` clauses and sizes (o:60-76)

- I let the expected type fix a type parameter that a call leaves open (P-48). That includes an inner call, which takes the outer declaration's parameter type as its expected type (P-51).
- I write a product of sizes in the same order everywhere: `s0 s1` and `s1 s0` are different sizes, while products of constants fold (`2 3` is `6`) (P-55).
- I use only the three built `where` forms. I put an `extends` entry under a `where` clause only when the clause holds trait constraints alone (F-255).
- I never rely on a conditional extension at run time: walk and the compiled runtime apply it at every instance (R-774).
- I never rely on walk to enforce a method's `where` condition on a dotted call (R-777, R-1313).

Limit: it is unclear which of P-48 and P-51 walk carries out (see 2.13).

### Numbers (o:78-110)

- I replace the team's type names: `Int` by `ZZ32`, `Long` by `ZZ64`, `Float` by `RR64`, `BigNum` by `ZZ`, `UnsignedLong` by `NN64`. I write a catch-all `typecase` arm as `x: Any =>`, and I check that every name in a tuple arm names a type (R-1064).
- I never extend a number object. I declare my own number types below `Number`.
- I write no exponent literals: `0.000000001`, not `1.0E-9`.
- At a typed place, a numeral converts from its exact value: exactly into the integer types and `QQ`, with one rounding into `RR32` and `RR64`. Elsewhere it takes its default: `ZZ32` (or `ZZ64` or `ZZ` when it does not fit), or `RR64` with a radix point. The default stays with an untyped variable, so after `x = 0.1`, `q: QQ = x` is refused.
- For my own number type to take numerals, I give it a numeral coercion. To take folded constants, it also needs a coercion from the constant's default type (`ZZ32`, `QQ`). Coercions do not chain.
- In a test of run-time arithmetic I give every operation a variable operand, because an expression of numerals alone folds exactly before the checker. So `2147483647 + 1` is a `ZZ64`, and `0.1 + 0.2 = 0.3` is `true`.
- I write lossy conversions out, as `x.asRR64` for a `ZZ64`. A generic call promotes to the narrowest type that all its arguments coerce into, not to a join.
- A numeral can select a declaration strictly more specific than the one its default type fits, through a coercion: `k(5)` runs `k(x: NN32)`. It cannot select a sibling: `f(1.5)` runs `f(x: RR64)`, not `f(x: RR32)`. I avoid declaring `g[\T\](x: T)` beside `g(x: NN32)` and calling it on numerals (R-1017).
- To convert between integer types I use the checked getters (`.asZZ32` and the rest) or the low-bits functions `narrow`, `widen`, `signed`, `unsigned` and `big`. From a `ZZ`, only the getter converts.
- In generic code over `T extends Number`, I call no operator on a `T`. I write the function once for each number type.
- I expect `=` between two numbers of different types to be `false`, with no error, unless a coercion links the types: a `ZZ64` against an equal `RR64` is `false`.
- `/` on two integers gives a `QQ`. I truncate with `DIV`. For a float I write `(1.0 s) / n` for `ZZ32` values, or `s.asRR64 / n.asRR64` for `ZZ64` values.
- An integer power at a negative exponent raises, except for the bases 1 and -1. For a fraction I use a float or `QQ` base.

Limit: when a folded result is whole, or has a radix point, its default type is unclear (see 2.16).

### Reductions and comprehensions (o:112-116)

- In a program for both paths, I write the static argument of `SUM`, `PROD`, `BIG MAX` or `BIG MIN` when the result goes into a field, a top-level variable, a method's return or an assignment (R-1008).
- When I write a reduction without an identity, I declare `simpleJoin` at `R`, never at `Any` and never untyped. I do not copy the team's tests.

Limits: the syntax of a written static argument is not shown. What `BIG MAX` does over an empty generator is not stated.

### Implementation limits (o:118-122)

- I write every parameter type (R-405). A return type may be left out.
- In a strided subscript I write the lower bound out, as `[0:3:2]`, never `[:3:2]`, because walk counts the implicit form wrongly (R-609). The text implies this workaround but does not state it.

## 2. Passages that send a worker wrong, read two ways, or use a term the core does not give

1. **o:7, "If no rule here decides the case, explore it."** This can send a worker wrong. The core sends a worker to explore only when the record does not settle the question, and POSITIONS, FACTS or the ledger can settle a case that this page omits. A literal reader switches to exploring too often. Suggest: "If neither this part nor the record decides the case". Confidence 0.7.
2. **o:3, P-N scope.** This reads two ways. "A sentence without one states a fact of the tree", but most P-N citations sit in a paragraph's first, bold sentence. The sentences after it in the same paragraph, such as o:15 after "(P-45)", o:88 ("Elsewhere a numeral takes its default…") and o:110 (`/` gives `QQ`), then become "facts, not decisions" by the letter. Whether a P-N covers its sentence or its paragraph changes what a worker may cite as a decision. Confidence 0.6.
3. **o:3, "fact of the tree".** The core never uses this term. It is easily confused with a FACTS entry (F-N), which o:9 treats separately. It also leaves a worker without a citation for such a sentence: the core asks for a brief, a record entry or a primary source, and the orientation is none of these. Confidence 0.45.
4. **o:5, which source wins.** It ranks `Papers/` above the Working Draft, but not `Papers/` against the revised `Specification/`, which is the specification that CLAUDE.md judges by. A worker who finds the two disagreeing cannot tell whether that is a conflict to explore. Confidence 0.55.
5. **o:9, "test it as one with a row".** This reads two ways: test it as you would test a defect that has a row (an XXX expected failure?), or as the defect that has the row. The core does not say how a defect with a row is tested. Confidence 0.55.
6. **o:3 against several passages, "A rule holds on both paths unless it names one".** Several passages state a difference between the paths as a mechanism rather than marking it a defect:
   - o:47: walk runs code without the `Index` bound, and the checker refuses it.
   - o:62: the pointer to `compiler.md`, "The checker's gaps", suggests P-48 and P-51 are checker-only.
   - o:82: the tuple-arm binding is said to happen "under walk", and the checker is not mentioned.
   - o:96: "Walk converts … by its run-time type; the checker chooses statically".
   - o:120: walk runs an untyped parameter.

   Under P-180 (o:7) each is a defect, but none carries a row except R-1064. A worker cannot tell a defect from a different way of reaching the same outcome. Confidence 0.6.
7. **"Silent defect" marking is uneven (o:9).** No error on one path is the stated test, and o:47 (walk and the `Index` bound), o:82 (R-1064) and o:120 (walk and untyped parameters) meet it without the mark. A worker who scans for the mark misses them. Confidence 0.55.
8. **"exclusion" with two meanings.** o:5 and o:34 use "the exclusion rule", which the core defines as no type extending two instantiations of one generic trait. o:17 uses "exclusion is read over the whole tuple", meaning overloads that exclude each other. A worker can apply P-152 to the wrong thing. Confidence 0.45.
9. **o:17, P-152.** I cannot state the rule from this sentence: read over the tuple rather than how, and with what result? Its pointer is walk's part ("What walk checks"), although the rule holds on both paths, so it reads as walk-only. Confidence 0.8 that a worker cannot act on it without opening `interpreter.md`.
10. **o:38, "A `comprises` clause speaks of values (P-60)".** This gives no rule. The core already says that `comprises` speaks of values, and what follows from it (may an unlisted subtrait exist?) is not said. Confidence 0.75.
11. **o:38 (P-147) beside o:22 (P-149).** "Bodies that together cover an inherited abstract method's parameter types define it" seems to accept an object whose inherited bodies cover an abstract method. o:22 says both paths refuse an object that inherits the abstract method from one trait and its body from another. Whether the bodies of P-147 must be declared in the type itself is not said. Confidence 0.45.
12. **o:24, the `h` example.** "The checker refuses `h(self): ZZ32` … beside `h(x: String)`." It does not say whether walk refuses this pair too. The next sentences say walk refuses the case of the library's operators, so the reader cannot tell what each path does in each case. Confidence 0.5.
13. **o:62, "If a call fails as written, a call written as its argument takes…".** This reads two ways: which call fails, the outer one or the inner one? It also does not say whether walk carries out P-48 and P-51. The core says walk instantiates reductions only at a declared local or return type, which suggests it does not. Confidence 0.55.
14. **o:64, P-55.** "Sizes are compared by their written form" carries a P-N, which makes it a decision, but its pointer is "The checker's gaps". A worker cannot tell whether `s0 s1` ≠ `s1 s0` is the rule or a gap to be fixed. Confidence 0.4.
15. **o:66, "Three `where` forms are built".** o:75 then says that walk and the compiled runtime apply a conditional extension at every instance, so the first form is built in the checker only. "Built" sends a worker to rely on it at run time. Confidence 0.55.
16. **o:92, the default type of a folded constant.** "A quotient that is not whole … defaults to `QQ`" and "any other result … takes its default" do not settle these cases:
    - `x = 0.1 + 0.2`: `RR64` because of the radix point, or `QQ` as a quotient that is not whole?
    - `x = 2.0 * 3`, a whole result from a radix-point operand: `ZZ32` or `RR64`?

    The core's phase 4 ("a numeral, a quotient of two numerals or a boolean") does not settle them either. If the answer is `ZZ32`, a later `x / 4` gives a `QQ`, a large surprise. Confidence 0.6.
17. **o:52, "a float by its bits".** This sits under "Where a type declares no `=`", yet `RR64` presumably declares its own `=`. It can be read to mean that `=` on floats compares bits (`NaN = NaN`, `0.0 ≠ -0.0`). Confidence 0.4.
18. **o:42, "one that lists only `...`".** The core does not give the `...` form of a `comprises` clause. Confidence 0.35.
19. **o:68, "a `where` clause of trait constraints alone".** "Trait constraint" is not defined, so a worker cannot tell which `where` clauses F-255 hits. Confidence 0.4.
20. **o:47, where to write `I extends Index`.** "In a generic of your own that runs under walk or is checked against the one library" names almost every case. The exception, a compile against the prelude, which lacks `Index` (o:11), is left for the reader to infer. Confidence 0.35.
21. **o:80, "Declare a program's own number type below `Number` (P-160)".** P-160 is the Meet Rule entry of o:24. The consequence, that such a type with its own `+` must also declare `excludes { HasRank }`, is not cross-referenced here. Confidence 0.4.
22. **o:114, "write the static argument there".** The syntax is not shown, and the core shows none. "In a program for both paths" leaves open whether a walk-only test needs it. Confidence 0.45.
23. **o:116, "a generic one fails at its first join".** This reads two ways: a generic reduction that declares `simpleJoin` at `Any`, or any generic reduction? "The string reduction `BIG //`" names an operator that the core does not give. Confidence 0.4.
24. **o:122, R-609.** "Counts from the wrong end" does not obviously match the example: `"bd"` is indices 1 and 3, aligned from `b`, not from the axis's right end. The workaround (write `l` out) is not stated. Confidence 0.35.
25. **o:11, which library a worker's own compile should use.** The rules hold for the one library, but nothing says that a worker's compiled test of a rule must set `FORTRESS_LIBRARY=one`. A worker who compiles with the default prelude will see `QQ`, `Index` or `/` fail and may record it as a defect. Confidence 0.5.

## 3. Repair history, and detail that changes no action and prevents no misunderstanding

I found no repair history: no passage tells how or when a rule came to be. The contrasts with the team's code ("Unlike in the Working Draft", o:47; "The team's `Int` … do not exist", o:82; "Do not copy the team's tests", o:116) each change an action or prevent a misreading of the team's sources, so I would keep them. These passages fail both of Astra's questions, or nearly so:

- **o:84, the meanings of `n`, `m`, `r`, `v` and the `3.125` example.** These matter only to a worker who writes a numeral coercion with a `where` clause, and o:90 already sends that worker to `library.md`. Every other worker needs only "a numeral type has no getters and no `=`" and "no exponent". Confidence 0.5.
- **o:92, the full list of folded and unfolded operators, including "`^` up to the exponent 4096" and the `-0.0` case.** The action ("a test of run-time arithmetic needs a variable operand") does not depend on the list. The unfolded entries (wrapping, bitwise, shifts) help only in diagnosis. Confidence 0.45.
- **o:116, "lifts its elements to `Maybe[\R\]` inside the reduction" and "`BIG MAX` over a generator still answers `R`".** These describe internal mechanism. Only the `simpleJoin` rule after them changes what a worker writes. Confidence 0.5.
- **Text that repeats the core without adding an action:**
  - o:80, first clause: the number types are flat siblings.
  - o:62, first clause: an unfixed type parameter takes its bound. Only "narrowed by the expected type" is new.
  - o:38: "A `comprises` clause speaks of values".

  Confidence 0.5.
- **o:54, "a function may be found unequal to another that behaves the same".** It changes no action for code that never compares functions. Confidence 0.35.
- **o:92, "`||` of string literals folds too (P-171)".** It matters only together with the `SEQV` identity of literals in o:56, and is not linked to it there. Confidence 0.35.
- **o:58, P-154.** A pointer with almost no rule of its own. Keep it only if workers do compare tuples or lists with `<`. Confidence 0.3.
