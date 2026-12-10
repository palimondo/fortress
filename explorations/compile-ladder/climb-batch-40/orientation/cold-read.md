# Cold read of the orientation (climb-batch-40)

Read: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md` (the core) and `orientation.md` in this folder, nothing else. Line numbers are those of `orientation.md`. "Both paths" below means walk and `fortress compile` with `FORTRESS_LIBRARY=one`, as line 11 sets it. I read "Astra's two questions" as the brief's own words: does the passage change an action, and does it prevent a misunderstanding.

## 1. What I would do differently, section by section

### Preamble (lines 1-11)

- **Citing.** For a sentence that names a P-N, I cite the POSITIONS entry as a curator's decision. For a sentence with no P-N, I cite the code or a test that shows it, never a POSITIONS entry. Limit: some sentences carry a P-N and also state what the tree does ("Both paths also refuse these (P-149)", l.21; "Seven are value objects (P-178)", l.82). The convention does not say whether such a sentence is also known to hold in the tree.
- **Defects.** If either path departs from a rule here, or the two paths differ, I record or fix a defect (P-180). I do not treat the behaviour as a rule. Limit: the rules hold for the one library. A default `fortress compile` checks against the compiler's prelude, which lacks `QQ`, `Index` and `=` over `Any`, and has `/` only at `RR64`. I leave those gaps in the prelude unfixed. To test a rule on the compiled path I would compile with `FORTRESS_LIBRARY=one`. That is my inference: the page does not say it.
- **Which source wins.** The type papers win over the Working Draft (`Specification-1.0-frozen/`), and `Specification/` is being revised to follow them (P-26). I would not copy a Working Draft example that `Specification/` marks "Not allowed". I would not trust a team test, a team note or my training about the team's walk.
- **Acceptance is not validity.** If one path accepts a program, that does not make it valid, and walk's load check refuses some valid programs. Before I change a program or walk over a refusal, I look the case up in `interpreter.md`, "What walk checks".
- **Defects cited by an F-N** (for example F-255): I test them as I would a ledger row and cite the F-N.

### Dispatch and overloading (lines 13-32)

- Overloads may differ in their static-parameter bounds alone (P-45). I judge exclusion, specificity and the meet on declared domains: the union over the instantiations within the bounds. The more specific declaration's return type must be a subtype at every allowed instantiation. The order in which declarations are written never matters.
- With static parameters, exclusion is judged over the whole tuple of parameter types, and two instantiations of one generic type share no value (P-152). So I would not add `excludes` clauses that the `o[\T\]` pattern does not need.
- I never declare a top-level function that is more specific than a functional method of the same name, even within one component. I check this by hand: walk loads such a function, and the checker misses it when the method belongs to a library trait (R-1385, R-1425). Limit: the page gives no remedy.
- Duplicates: two functional methods with equivalent parameter types are duplicates wherever `self` stands. A trait must not declare one method both abstract and with a body at the same types. An object that inherits the abstract method from one trait and the body from another must declare the method itself (P-149).
- Any trait of mine that declares a functional `+`, `-`, `MIN` or `MAX` needs one of three remedies: `excludes { Number }`; `excludes { HasRank }` if the trait extends `Number`; or the operator moved into an object. An abstract functional method counts as an overload for the Meet Rule (P-160). I confirm the result under walk with an empty cache, because the checker misses the clash against the library's operator (R-918).

### Traits and objects (lines 34-60)

- I check the exclusion rule (no type extends two instantiations of one generic trait) with the compiled checker, because walk runs a type that breaks it (R-416).
- I write `override` only to widen. The inherited parameter types must be strictly narrower than mine. To replace a method at the same parameter types, I redeclare it without `override`. I never write a Java-style `override` in the library: under walk it stops every program. The overriding return type must be a subtype.
- A `comprises` clause may name indirect subtypes (P-60). Several narrower bodies may together define an inherited abstract method if they cover it (P-147).
- In a self-typed trait I use `self` as the type parameter with no cast. Every type that extends `T[\A\]` must itself be an `A`. Only the checker enforces this (R-893).
- I bound every index parameter with `I extends Index`. I subscript with a `ZZ32`, the only integer type that extends `Index`, or with a tuple of `Index` values. Limit: this holds under walk and the one library. The prelude has no `Index`.
- **Equality.** Where a type declares no `=`, `=` is `SEQV`, and a value object compares its fields by `SEQV`. A string field therefore compares by identity. I give each value object of mine an `=`, or I compare its parts. Tuples of four or more elements have no `=`, so I compare them element by element (R-923). I use `≡` and `≢` on booleans only. A test that builds its strings from literals hides the identity problem, because equal literals are one object (P-171). That last point is my inference.
- Pairs, triples and lists have `<` only where their element types do (P-154).

### Static parameters, `where` clauses and sizes (lines 62-78)

- I expect a type parameter that a call does not fix to take the expected type of the enclosing call's parameter, tried one declaration at a time, so `takesBox64(mk())` instantiates at `ZZ64` (P-48, P-51). Limit: the page does not say whether walk does this (see section 2).
- I write a size product in one fixed order everywhere: `s0 s1` is not `s1 s0`, while numeral products fold (P-55).
- I use only the three `where` forms that are built (P-151). I do not rely on run-time dispatch to honour a conditional extension: both run times apply it at every instantiation (R-774). Under any other `where` clause, the checker treats an `extends` entry as unconditional (F-255). Walk does not enforce a method's condition on a dotted call (R-777, R-1313).

### Numbers (lines 80-112)

- **Names.** I never write `Int`, `Long`, `Float`, `BigNum` or `UnsignedLong`. I map them to `ZZ32`, `ZZ64`, `RR64`, `ZZ` and `NN64`. Nothing may extend one of the seven number objects, so a number type of my own goes below `Number`.
- **typecase.** The catch-all arm is `x: Any =>`. A tuple arm binds every element as `name: Type`.
- **Numerals.** A numeral has no exponent: I write `0.000000001`, not `1.0E-9`. At a typed place a numeral converts exactly, with one rounding into `RR64` or `RR32`. Elsewhere it takes its default: `ZZ32`, then `ZZ64` or `ZZ` if it does not fit, or `RR64` with a radix point. To keep a value exact I type its binding: `q: QQ = 0.1` is exact, but `x = 0.1` followed by `q: QQ = x` is refused.
- **A number type of my own** needs three things: a numeral coercion, generic over `nat n, r, v`; a coercion from `ZZ32`, or from `QQ`, for folded constants; and a prefix `-` for negated numerals (P-174, P-176).
- **Folding.** Expressions of numerals alone fold exactly before the checker (P-173). To test run-time arithmetic (overflow, `DivisionByZero`), I put a variable in the expression.
- **Conversions.** A conversion is implicit only where it is exact, so I write `asRR64` to take a `ZZ64` to `RR64` (P-59, P-74). A generic call promotes its arguments to the narrowest type they all coerce into. "Ambiguous coercion" means that several declarations apply only by coercion and none is more specific.
- **Numerals and overloads.** A numeral can run a more specific overload through its coercion: `k(5)` runs the `NN32` overload (P-46).
- **Integer conversions.** `asZZ32` and its sibling getters keep the value or raise `IntegerOverflow`. `narrow`, `widen`, `signed`, `unsigned` and `big` keep the low bits and never raise (P-161).
- **Generic code over `Number`.** It cannot use arithmetic, so I write one overload per number type (P-165). `=` between two number types that no coercion connects is silently `false`, as for a `ZZ64` against an `RR64`. I convert one value before I compare them.
- **Powers and division.** An integer base at a negative exponent raises, so for a fraction I use a float or a `QQ` base (P-153). `/` on two integers answers a `QQ`. `DIV` truncates toward zero. For a float result I make one operand an `RR64`.

### Reductions and comprehensions (lines 114-118)

- At the places where walk ignores the declared type, I write the static argument of `SUM`, `PROD`, `BIG MAX` and `BIG MIN`. Those places are a method's return, a field, an assignment and a top-level variable. Without the argument, walk sums in the elements' type (R-1008). Limit: the page does not show how to write the argument.
- A reduction of my own without an identity extends `AssociativeReduction[\R\]` and declares `simpleJoin` at `R`, not at `Any`. I would not copy the team's tests.

### Implementation limits (lines 120-124)

- I write every parameter type, in object expressions and trait methods too (R-405). A function may omit its return type: it is taken from its api declaration, or else from its body.
- Under walk I would not use `[:b:c]` without a lower bound (R-609). Writing the lower bound is my own workaround: the page gives none.

## 2. Passages that would send a worker wrong, read two ways, or use a term the core does not give

1. **l.7 against the core: which differences between the paths count as defects.** "Where the two paths differ, the difference is a defect, not a rule (P-180)." The core says walk switches off the type checker until the switch-over, so walk runs ill-typed programs. Several passages describe walk running what the checker refuses: l.49 "Walk checks no static types, so it runs the code without the bound", l.108 generic arithmetic over `T extends Number`, and l.98 "Walk converts ... by its run-time type; the checker chooses statically". Some of these are labelled defects (R-416, R-893), and others are stated as plain behaviour. A worker cannot tell whether walk's acceptance of a type error needs a ledger row. Confidence: high.
2. **l.26, "walk refuses the program at load with an empty cache (R-342)".** One reading: walk refuses only when the cache is empty, so a warm cache hides the error, and R-342 is that defect. The other reading: the refusal leaves an empty cache. The difference decides whether a worker must clear the caches before trusting a clean load. Confidence: high.
3. **l.94, the default type of a folded constant that contains a radix-point numeral.** "A quotient that is not whole stays `n / d` and defaults to `QQ`" suggests that `y = 0.1 + 0.2` is a `QQ`, that `z = 1.5 + 1.5` is a `ZZ32`, and that l.110's `2.0^(-1)` is the `QQ` 1/2. Yet `0.1` on its own defaults to `RR64` (l.90). The page does not say whether a radix point in the operands keeps the `RR64` default. Confidence: medium-high.
4. **l.122, "The rule covers an object expression's method: walk follows it, and the compiled checker refuses it."** "The rule" could be "write every parameter type" or "a method takes its type from the one inherited abstract method". "It" could be the rule or the untyped parameter. Confidence: medium-high.
5. **l.11 against l.3 and l.7: does a departure by the prelude count as a defect?** l.3 says "a rule holds on both paths", and l.7 says a departing path has a defect. l.11 says the prelude lacks some rules and not to fix them there. A worker on a default compile cannot tell whether a prelude gap needs a ledger row, or whether to switch to `FORTRESS_LIBRARY=one` first. Confidence: medium.
6. **l.64, P-48 and P-51 on walk.** The page states the rule for both paths, but walk has no static types, and the core says a self-bounded parameter "stays open" under walk. Does walk narrow by the expected type, so that `takesBox64(mk())` runs, or does it give `BoxT[\Any\]` and fail to dispatch? Confidence: medium.
7. **l.68-78, "Three `where` forms are built".** The silent defects that follow show that conditional extension is enforced only by the checker: both run times apply it at every instantiation (R-774). "Built" therefore reads as "built on both paths", which is not true at run time. Confidence: medium.
8. **l.21-24 against l.40 (P-149 against P-147).** P-147 says "Bodies define an inherited abstract method where their parameter types lie at or below the method's and together cover them". P-149's second bullet refuses an object whose body is inherited from a sibling trait. It is unclear whether P-147's bodies must be declared in the type itself. Confidence: medium.
9. **l.100, R-1017.** The rule compares the overload against the parameter types "of the declaration that fits its default type". For `g[\T\](x: T)` that is `ZZ32` at the instantiation, which `NN32` is not below. The declared domain is `Any`, which `NN32` is below. The page never states the correct outcome, running `g(x: NN32)`, so a reader can take the defect for the rule. Confidence: medium.
10. **l.86, "a numeral type has no getters".** This can be read as forbidding `5.asZZ64`, while l.90 says a numeral at a receiver takes its default type, so `5.asZZ64` is `ZZ32`'s getter. Confidence: medium.
11. **l.96, "A negated numeral, as `-3`, is the type's prefix `-` on the coercion's result for `3`."** The paragraph is about a program's own type, but the sentence does not limit itself to that. Read for library types, `x: ZZ32 = -2147483648` would overflow on `2147483648`, and `u: NN32 = -3` would be a run-time `-`, not a static refusal. l.94 says prefix arithmetic on numerals folds. Confidence: medium.
12. **l.17, "exclusion".** Here the word means that two overloads' parameter types exclude each other. In l.5 and l.36, "the exclusion rule" means that no type extends two instantiations of one generic trait. The paragraph also leaves the reader to work out why `Box[\T\]` matters: when the two `T`s differ, the `Box` elements exclude; when they are equal, `P` and `Q` exclude. One sentence saying so would help. Confidence: medium.
13. **l.38, "An `override` in a trait also overrides in every type below it."** The page does not say what a worker should do differently because of this. Can a subtype still declare the narrower method? Does the override displace a subtype's own declaration? The sentence "To replace one at its own parameter types, declare it again without `override`" also sits next to l.21's duplicates rule, and it is unclear why a redeclaration in a subtype is not a duplicate. Confidence: medium-low.
14. **l.49, "in a generic of your own that runs under walk or is checked against the one library".** The next sentence says walk does not check the bound, so "runs under walk" reads as a reason with no effect. The real point is probably future-proofing for the switch-over, plus not writing it against the prelude, which has no `Index`. Confidence: medium-low.
15. **l.19 and l.26-32: remedies.** l.19 forbids a top-level function more specific than a functional method, but gives no remedy, such as declaring the narrower case as a method of `V`. l.26-32 does give remedies. The Numbers section's "Declare a program's own number type below `Number`" (l.82) does not point to l.29, which is needed as soon as that type declares `+`. Confidence: medium-low.
16. **l.66, "compared by their written form ... `2 3` is `6`".** These conflict unless "written form" means after folding. Confidence: low.
17. **l.116, "the checker sums in `RR64`".** The checker chooses the type and the compiled program sums. l.116 also says "a top-level variable stops the load" without saying why, and gives no workaround, though "without a written static argument" implies one. Confidence: low.
18. **l.5, "Do not copy its examples that the revised specification ... marks 'Not allowed'".** Whose examples, and where the mark is, needs a second reading. Suggested wording: "`Specification/` marks 'Not allowed' each Working Draft example that breaks the exclusion rule (P-97). Do not copy those." Confidence: low.
19. **Terms the core does not give:**
    - "expected type" (l.64, l.116) is used but not defined.
    - `comprises` "that lists only `...`" (l.44): the `...` form is not explained.
    - `0#4` (l.116): range syntax. The core uses `0#n` without defining it either.
    - `Maybe` (l.118) is not given.
    - `Half` (l.96) is presumably made up, but it is not marked as such, while `Byte` points to `library.md`.
    - `Shape` and `Round` (l.15): the example needs `Round` to extend `Shape`, and the page does not say so.
    - "with an empty cache" (l.26): see item 2.

    Confidence: low to medium. Each term costs a moment but rarely leads a worker astray.

## 3. Repair history, or detail that changes no action and prevents no misunderstanding

The page has almost no repair history, and I found no "was fixed" or batch narrative. Candidates for trimming:

1. **l.94, the fold limits.** "a power only where the exponent is at most 4096 in magnitude and the exponent times the base's bits is at most 65536", and "CHOOSE only where `min(k, n - k)` is at most 4096 and `n` has at most 64 bits". No ordinary program reaches these limits. Only a worker testing the fold needs them, and the compiler or library part can hold them. Confidence: medium.
2. **l.122, walk's treatment of untyped parameters.** "Walk gives a function's untyped parameter the type `Any`, and an object's method the abstract method's type. Under walk, a trait's method's untyped parameter stays `Any`." Once the rule "write every parameter type" is given, only the error messages ("Missing parameter type for", "does not define an abstract method declared in type") help a worker recognise the case. The mechanism changes no action. Confidence: medium.
3. **l.118, "The library lifts their elements to `Maybe[\R\]` inside the reduction".** This is mechanism. The fact a worker needs is that `BIG MAX` answers `R`. Confidence: low-medium. One gap: the page does not say what a reduction without an identity answers over an empty generator, and that would change an action.
4. **l.84, the second half of the R-1418 detail.** "The checker and walk's load accept a bare name beside such an element ... The code generator then stops, and walk stops when the clause runs". The rule "bind each element as `name: Type`" already settles the action. The rest is the defect's symptoms. Keep at most the row number. Confidence: low.
5. **l.86, "No numeral value exists at run time, so".** The reason causes item 2.10 and changes no action. Confidence: low.

I would keep the error-message quotations (l.19, l.82, l.84) and the comparisons with Java, Scala and Haskell (l.24, l.40, l.47, l.58, l.92). Each prevents a specific misunderstanding.
