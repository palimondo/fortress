# Cold read of the orientation (climb-batch-41)

I read `CLAUDE.md`, the core of the `fortress-repo` skill (`.claude/skills/fortress-repo/SKILL.md`) and `orientation.md` in this folder. I read no other file. Confidence is a number from 0 to 1. It is how sure I am that a worker would misread the passage.

## 1. What I would do differently, section by section

### Preamble (the five paragraphs before "Dispatch and overloading")

- **Which source wins.** I would take a sentence that names a P-N as the curator's decision, and cite that P-entry. I would take a sentence without a P-N as a fact of the tree, and cite code or a test for it, never POSITIONS. Where the Papers and the Working Draft (`Specification-1.0-frozen/`) disagree, I would follow the Papers and `Specification/`. I would not copy any Working Draft example that `Specification/` marks "Not allowed". A team note, a team test or my own training may describe the team's walk correctly and still be wrong for the revival.
- **Path differences are defects.** If walk and the compiled path behave differently, I would record or fix the difference as a defect and never code to it. I would not take "one path accepts it" as proof that a program is valid. If walk refuses a program, I would look in `interpreter.md`, "What walk checks", before I change the program or walk.
- **Testing a known defect.** For a defect named by R-N, or by F-N in place of a row, I would write the test as for a ledger row and cite the entry. I would treat "Silent defect" as a warning that at least one path gives no error.
- **The compiled path.** I would test these rules there only with `FORTRESS_LIBRARY=one`. I would not patch the compiler's prelude, even though it lacks `QQ`, `Index`, `=` over `Any`, and `/` away from `RR64`.
- **Limits.**
  - The preamble does not say how to tell which of two team decisions is the later one.
  - It does not rank `Specification/` against the Papers where the revision is not finished.
  - It does not say whether a worker in building mode records or fixes a difference.
  - It does not say whether a compile without the variable that breaks a rule counts as a defect.

### Dispatch and overloading

- **Ordering overloads.** I would let overloads differ only in their static-parameter bounds, and judge specificity on declared domains. The Return Type Rule must hold at every allowed instantiation. I would never rely on the order in which declarations are written: the most specific one runs, unlike a Scala or Haskell match.
- **Exclusion with static parameters.** For generic declarations I would read exclusion over the whole tuple of parameter types. Two instantiations of one generic type share no value.
- **Top-level functions beside functional methods.** I would never declare a top-level function more specific than a functional method of the same name, also within one component. This holds especially against `FortressLibrary` (for example `Vector`'s `+`), where neither path complains and the two paths run different code (R-1425). Instead I would make it a functional method of the subtype, or give it another name.
- **Duplicates.** I would not declare one functional method both abstract and with a body at the same parameter types. In an object that inherits the abstract method from one trait and the body from another, I would declare the method in the object itself.
- **The Meet Rule and the library's operators.** If a program's trait declares its own functional `+`, `-`, `MIN` or `MAX`, I would always do one of three things, even when no path refuses (R-342, R-918):
  - add `excludes { Number }`;
  - add `excludes { HasRank }` if the trait extends `Number`;
  - move the operator into an object.

  An abstract functional method counts as an overload for the Meet Rule.
- **Limits.**
  - Walk's load check for a top-level function is described only beside a trait of the same component. Other non-library components are not covered.
  - The library's array-and-number operators are listed only as `+`, `-`, `MIN` and `MAX`.

### Traits and objects

- **The exclusion rule.** I would check it on the compiled checker only. Walk runs a type that breaks it (R-416).
- **`override`.** I would write `override` only to widen, that is, where the inherited parameter types are strictly narrower than the new ones. To replace a method at the same parameter types, I would declare it again without `override`. I would never put a Java-style `override` in the library: it stops every program under walk.
- **`comprises`.** The listed types must cover every value of the trait. They need not name each direct subtype.
- **Implementing an abstract method.** I would accept several narrower bodies that together cover it (P-147).
- **Self-typed traits.** In a self-typed trait I would return `self` as the parameter type without a cast. I would make every type that extends `T[\A\]` an `A`; only the checker enforces this.
- **Indexes.** I would bound an index parameter `I extends Index` in the library and in my own generics, and use `ZZ32` indexes. For several dimensions I would use a tuple index, `m[i, j]`.
- **Equality.** I would give `=` to any value object that holds strings, or compare its parts. I would not use `=` on tuples of four or more elements (R-923). I would use `≣`, `SEQV` or `===` for strict equivalence, and `≡` only on booleans. These two glyphs are easy to confuse.
- **Order.** I would order pairs, triples and lists only where their element types are ordered.
- **Limits.**
  - It does not say whether "parameter types" includes `self` (item 10 below).
  - It does not say how P-147's bodies relate to P-149's inherited body.
  - It does not say what walk does with a `ZZ64` index.

### Static parameters, `where` clauses and sizes

- **Instantiation from the expected type.** I would expect a type parameter that the call does not fix to take its bound. The call's expected type narrows it only after no declaration applies as written, and then one declaration at a time (P-48, P-51).
- **Sizes.** I would write size products in one fixed order, since `s0 s1` is not `s1 s0`. Constant sizes multiply out.
- **`where` clauses.** I would use only the three built forms. For a conditional extension, the clause must bind no variable and state only `T extends SomeTrait`. I would not rely on walk or the compiled runtime to respect a conditional extension (R-774), or on walk to enforce a dotted call's condition (R-777, R-1313). I would not rely on the checker for any other `where` form (F-255).
- **Limits.**
  - It does not say whether P-48 holds under walk.
  - It does not show the syntax of a conditional extension.

### Numbers

- **Old type names.** I would never write `Int`, `Long`, `Float`, `BigNum` or `UnsignedLong`.
- **`typecase` arms.** I would write the catch-all arm as `x: Any =>`, and type every element of a tuple arm, as in `(n: ZZ32, s: String) =>`.
- **Where a numeral takes its type.** I would expect a numeral to take the declared type of a typed place: exactly into the integer types and `QQ`, with one rounding into `RR64` and `RR32`. Elsewhere it takes its default (`ZZ32`, `ZZ64`, `ZZ`, or `RR64` with a radix point), and the value keeps that type. I would write no exponent syntax: `1.0E-9` does not parse.
- **A program's own number type.** I would declare it below `Number`, never below one of the seven value objects. I would give it two kinds of coercion:
  - a numeral coercion generic over `NaturalNumeral[\n, r, v\]`, for numerals;
  - a coercion from each default type that a folded constant can have (`ZZ32`, `QQ`), since coercions do not chain.

  I would give the type a prefix `-` for negative numerals.
- **Folding.** I would expect an expression of numerals alone to fold exactly: `2147483647 + 1` is a `ZZ64`, and `0.1 + 0.2 = 0.3` is `true`. So I would give every test of run-time arithmetic a variable operand.
- **Conversions between types.** I would write lossy conversions out, as `x.asRR64` for a `ZZ64`. I would expect a generic call to promote to the narrowest type that all its arguments coerce into, not to a join.
- **Numerals in overloaded calls.** A numeral can run a more specific declaration (`k(5)` runs the `NN32` overload beside the `Any` one) but not a sibling (`f(1.5)` runs the `RR64` overload, not the `RR32` one).
- **Integer conversions.** I would use the checked getters (`asZZ32`, `asZZ64`, `asNN32`, `asNN64`, `asZZ`). For low bits I would use `narrow`, `widen`, `signed`, `unsigned` and `big`. From a `ZZ` I would use only `.asZZ32` and the other checked getters.
- **No generic arithmetic.** I would write no arithmetic on a `T extends Number`. I would declare such a function once for each number type.
- **Equality between number types.** I would never compare a `ZZ64` with an `RR64` by `=`: the answer is silently `false`.
- **Powers and division.**
  - An integer `^` answers the base's type, and a negative exponent raises unless the base is ±1. For a fraction I would write `2.0^(-1)` or `(2/3)^(-1)`.
  - `/` on two integers answers a `QQ`. I would truncate with `DIV`. For a float I would write `(1.0 s) / n`, or `asRR64` on each `ZZ64` operand.
- **Limits.**
  - It does not say which operator may take a numeral type.
  - It does not say whether walk's run-time conversion, which differs from the checker's static choice, is a defect.

### Reductions and comprehensions

- **The type of a sum.** Under walk, `SUM`, `PROD`, `BIG MAX` and `BIG MIN` without a static argument take their type only from a local variable's declared type or a top-level or local function's return type. A method's return type, a field, an assignment and a top-level variable do not give it, so there the two paths sum in different types (R-1008). I would bind the reduction to a typed local first.
- **Reductions without an identity.** I would make my own such reduction extend `AssociativeReduction[\R\]`, with `simpleJoin` taking and answering `R`, never `Any`. I would not copy the team's tests here. `BIG MAX` over a generator answers `R`, not a `Maybe`.
- **Limits.**
  - It gives no remedy for R-1008, and no syntax for a written static argument.
  - It does not say what an empty generator gives a reduction without an identity.

### Implementation limits

- **Parameter types.** I would write every parameter type, also in a method that defines an inherited abstract method and in an object expression. If walk refuses objects below a trait at load with 'does not define an abstract method declared in type', I would look for an untyped parameter in a method of the trait.
- **Limits.** It does not say whether walk uses an inferred return type to type a reduction (item 29 below).

## 2. Passages that would send a worker wrong, read two ways, or use a term the core does not give

1. **Preamble, "A sentence that names a POSITIONS entry (P-N) states a decision of the curator. A sentence without one states a fact of the tree."** Confidence 0.7.
   - Several sentences pair a decision with an observation of the tree's behaviour. "Only the compiled checker refuses a type that extends two instantiations of one generic trait (P-43, P-97)" is the clearest case. Read by this convention, "only the checker refuses" becomes a curator decision, which contradicts its "Silent defect" label. Other cases are "Both paths also refuse these (P-149)" and "Seven are value objects (P-178)".
   - The convention does not say whether a P-N in a bold opening sentence covers the rest of its paragraph. For example, the paragraph "Elsewhere a numeral takes its default" has no P-N. Is it a fact to cite from code, or part of P-173 and P-174?

2. **Preamble, "Where the two paths differ, the difference is a defect, not a rule (P-180)", against P-156.** Confidence 0.6.
   - P-156 says "Walk checks no static types, so it runs the code without the bound. The checker refuses it." It does not call this a defect. R-416 and R-893, which are the same kind of difference (walk runs a type the checker refuses), are called defects.
   - "Numbers" also gives "Walk converts a value other than a numeral by its run-time type; the checker chooses statically" with no label.
   - The core says walk switches the checker off until the switch-over. So a worker cannot tell which differences of the kind "walk accepts, the checker refuses" deserve a ledger row.

3. **Preamble, "write the test as for a row".** Confidence 0.55. The core gives no form for a ledger row's test. It names XXX expected failures only in the skill's description. The phrase becomes clear only after reading `tests-writing.md`, and this sentence does not point there; the paragraph before it does.

4. **Preamble, "The team's later decision wins over its earlier one (P-26)".** Confidence 0.45.
   - It gives no way to date a decision across the papers, the specification and the code.
   - It does not say which wins where `Specification/` has not yet been revised to follow a paper.
   - A worker could settle a library-against-paper conflict by git dates instead of exploring, which is what the core asks for when no decision settles a conflict.

5. **Preamble, paragraph 5, against "A path that departs from a rule here has a defect".** Confidence 0.4. It is unclear whether a compile without `FORTRESS_LIBRARY=one` that breaks a rule here is a defect to record or a known prelude gap.

6. **Preamble, "Record or fix it".** Confidence 0.3. It is unclear whether a building worker may fix a path difference it meets, or must switch to exploring, as the core says for gaps.

7. **Dispatch, P-45.** Confidence 0.3.
   - "at every instantiation that the argument types allow" does not say whose instantiations.
   - The `Shape`/`Round` example assumes, without saying so, that `Round` extends `Shape`.

8. **Dispatch, P-152 example.** Confidence 0.35. The example is valid only because the two declarations share `T` through `Box[\T\]`. At equal `T` the first parameters exclude each other, and at different `T` the `Box`es share no value. The passage does not say this. A worker may conclude that `P[\T\] excludes { Q[\T\] }` alone suffices, and drop the shared parameter.

9. **Dispatch, top-level function against a functional method.** Confidence 0.45. The passage covers three cases:
   - walk refuses only "beside a trait of the same component";
   - the checker refuses in general;
   - R-1425 covers `FortressLibrary`.

   What either path does against a functional method in another component is not said, whether that component is the program's own or a library component other than `FortressLibrary`.

10. **Dispatch, "duplicates, wherever `self` stands", against Traits, "`override` widens".** Confidence 0.5.
    - The duplicate rule appears to compare the whole parameter list, `self`'s position included.
    - The `override` rule ("inherited parameter types are strictly narrower than its own") makes sense only without `self`, because a subtype's `self` is always narrower.
    - So a worker who declares a functional method again in a subtype "at its own parameter types" cannot tell whether it replaces the inherited method, duplicates it, or overloads it.

11. **Dispatch, "Both paths also refuse these (P-149)".** Confidence 0.35. "Also" and the placement of P-149 leave unclear whether plain duplicates are refused on both paths, and whether P-149 covers the duplicate rule or only the two bullets.

12. **Traits, P-147, against Dispatch, P-149 second bullet.** Confidence 0.45. "Bodies define an inherited abstract method where their parameter types lie at or below the method's" does not say that the type itself must declare the bodies. Read loosely, it allows a body inherited from a second trait, which P-149 refuses.

13. **Dispatch, R-342, "only with an empty cache, and loads it with a filled one".** Confidence 0.5. It names neither the cache (the program's `interpreter_cache` entry, or the library's) nor how to empty it. A worker could probe once with stale entries and conclude that the program is valid.

14. **Dispatch, "FortressLibrary declares +, -, MIN and MAX between an array and a number".** Confidence 0.3. This reads as a complete list. A worker whose trait declares juxtaposition, `/` or `DOT` would conclude that nothing overlaps.

15. **Traits, self-typed trait, "or one that lists only `...`".** Confidence 0.4. The core never gives this form of `comprises`.

16. **Traits, P-156, "Of the integer types, only ZZ32 extends Index".** Confidence 0.35. It does not say what walk does with a `ZZ64` index. Next to "Walk checks no static types, so it runs the code without the bound", a worker may assume that walk accepts one.

17. **Static parameters, P-48 and P-51.** Confidence 0.5. The passage names no path, so by the preamble it holds on both. But it points to `compiler.md`, "The checker's gaps", and the core's own account of walk says only that a type parameter takes its bound. A worker may write `takesBox64(mk())` and expect walk to build a `BoxT[\ZZ64\]`.

18. **Static parameters, P-55, "compared by their written form: `2 3` is `6`".** Confidence 0.35. The example contradicts "written form" unless constants fold first. It leaves open whether `s0 2` equals `2 s0`.

19. **Static parameters, P-151, conditional extension.** Confidence 0.3. The passage does not show the syntax of "an `extends` entry under a `where` clause". "Binds no variable" depends on the idea of a `where`-clause variable, which only the third bullet shows.

20. **Numbers, typecase.** Confidence 0.3.
    - "A tuple arm reads each bare name as a type" contradicts "The checker and walk's load accept a bare name beside such an element". Read as a type, `x` would be undefined. The action, to type every element, is clear all the same.
    - Whether `else =>` is a valid catch-all is not said.

21. **Numbers, P-174, "A numeral type is valid only as the parameter type of a coercion or an operator".** Confidence 0.4. Which operator, and what for, is not said. The later rule that `-3` is the type's prefix `-` applied after the coercion suggests that negation is not one. A worker could declare `opr +(self, n: NaturalNumeral[\n, r, v\])`.

22. **Numbers, P-174, "each converts as a numeral does where it stands ... and is a ZZ where nothing fixes a type".** Confidence 0.3. The first clause implies a `ZZ32` default, and the last clause overrides it. A reader who stops early gets the wrong type.

23. **Numbers, "A place fixes a type where its declared type has a coercion from the numeral type: ... a parameter".** Confidence 0.35. For an overloaded function, it is unclear whether the parameter fixes the numeral's type before dispatch, or whether P-46 decides.

24. **Numbers, P-161, "big gives a ZZ. It is the only low-bits function on ZZ".** Confidence 0.35. "On ZZ" can mean "giving a ZZ" or "taking a ZZ". The consequence, that no truncating conversion out of `ZZ` exists, is not stated plainly.

25. **Numbers, fold, "a result that can be -0.0".** Confidence 0.25. It is unclear whether this means a result that is `-0.0`, or any operation that might give one.

26. **Reductions, R-1008.** Confidence 0.5. It names the defect but gives no action. A worker cannot tell whether to write a static argument (the syntax `SUM[\RR64\][...]` is not shown), bind the result to a typed local, or convert the elements.

27. **Reductions, AssociativeReduction, "BIG MAX over a generator still answers R".** Confidence 0.3. It does not say what an empty generator gives. A Scala or Haskell reader may expect an option, or a default value.

28. **Terms, "meet" and "met with".** Confidence 0.25. The core and the passage use both without defining them; "intersection" appears only in P-146.

29. **Implementation limits, "A function without a return type takes it from ... else from its body".** Confidence 0.35. It does not say whether walk uses a return type inferred from the body when it types a reduction. The core and R-1008 say that walk uses "a top-level or local function's return type". A worker may leave the return type off and get the join, or an overflow.

## 3. Repair history, or detail that changes no action and prevents no misunderstanding

I found no passage that is pure repair history. These passages fail both of Astra's questions, in whole or in part:

1. **Numbers, fold limits.** Confidence 0.6.
   - The sentences: "It folds a power only where the exponent is at most 4096 in magnitude and the exponent times the base's bits is at most 65536. It folds `CHOOSE` only where `min(k, n - k)` is at most 4096 and `n` has at most 64 bits."
   - The list of operators that the fold leaves alone, the shifts and the `-0.0` case.
   - A worker's action is already "a test of run-time arithmetic needs a variable operand". Only a worker on the fold phase needs these limits, and that worker reads the code.
2. **Implementation limits, the account of untyped parameters path by path.** Confidence 0.55.
   - The detail: walk gives `Any`; walk takes the abstract method's type in an object's method; the checker refuses an object expression's untyped parameter; a trait's method stays `Any`; "Inference ... is not built".
   - After "Write every parameter type", none of this changes an action. The only parts worth keeping are the load message 'does not define an abstract method declared in type' with its cause, and the pointer to R-405.
3. **Numbers, typecase, the R-1418 sentence.** Confidence 0.45. The sentence is "The checker and walk's load accept a bare name beside such an element ... The code generator then stops, and walk stops when the clause runs". The action, to bind each element as `name: Type`, is already given. The sentence only adds a confusing contradiction (item 20 above).
4. **Dispatch, "If another rule also refuses the function, walk gives that rule's message."** Confidence 0.3. It has a small value for diagnosis and changes no action.
5. **Borderline, keep.** These passages could look like detail, but each prevents a misreading:
   - the prelude's missing declarations (preamble, paragraph 5);
   - the refusal messages for extending `ZZ32`;
   - the comparisons "Scala's linearization accepts it", "unlike Java's `permits`" and "Unlike in the Working Draft".
