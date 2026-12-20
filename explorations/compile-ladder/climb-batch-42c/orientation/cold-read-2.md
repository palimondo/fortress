# Cold read 2: orientation.md

Read, and nothing else: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md` (the core), and `explorations/compile-ladder/climb-batch-42c/orientation/orientation.md`. Line numbers below are the orientation's. Confidence is how sure I am that a cold worker would go wrong there: high, medium or low.

## 1. What I would do differently, by section

### Preamble (lines 1-11)

- I cite a sentence that carries a P-N to POSITIONS. I cite a sentence without one to the code or a test that shows it, never to POSITIONS.
- When the team's sources disagree, the later one wins (P-26): `Papers/` over the Working Draft (`Specification-1.0-frozen/`). I do not copy a Working Draft example that `Specification/` marks "Not allowed". I do not trust a team note, a team test or my own training about how walk behaves.
- I treat any path that departs from a rule here as a defect, and any difference between the two paths as a defect too (P-180). I record it or fix it as `tests-writing.md` says. That one path accepts a program does not show that the program is valid. When walk refuses a program, I check `interpreter.md`, "What walk checks", before I change the program or walk.
- I test a defect that an F-N names in the same way as one in an R-N row, and cite the F entry. "Silent defect" means that at least one path gives no error, so a passing run proves nothing there.
- When I test a rule on the compiled path, I compile with `FORTRESS_LIBRARY=one`. Without that, the checker reads the prelude, which declares no `QQ`, no `Index` and no `=` over `Any`, and declares `/` only at `RR64`. I do not fix the prelude.
- Limits: these rules are stated for the one library only. The prelude's gaps are listed in `compiler.md` and are not this file's business.

### Dispatch and overloading (13-32)

- Overloads may differ only in the bounds of their static parameters. I apply the core's overloading rules to declared domains, and the Return Type Rule at every instantiation. The most specific declaration runs, whatever the order the declarations are written in.
- When declarations have static parameters, I judge exclusion over the whole tuple of parameter types. Two different instantiations of one generic type share no value.
- I never write a top-level function that is more specific than a functional method of the same name, not even in the same component. I move its body into the subtype as a functional method, or I rename it. I watch the library's functional methods such as `Vector`'s `+`: there neither path complains, and the two paths run different code (R-1425).
- Two functional methods at equivalent parameter types are duplicates, wherever `self` stands. An object that inherits an abstract functional method from one trait and its body from another must declare the method itself (P-149).
- Suppose a program's trait declares its own `+`, `-`, `MIN` or `MAX`. Then I declare the trait `excludes { Number }`, or `excludes { HasRank }` if it extends `Number`, or I put the operator in an object. I test walk's refusal with an empty cache (R-342). I do not expect the checker to refuse a clash with a `FortressLibrary` operator (R-918).
- Limits: walk's load refusal of a top-level function more specific than a functional method is stated only beside a trait of the same component.

### Traits and objects (34-60)

- I test the exclusion rule on the compiled path only, because walk runs a type that breaks it (R-416).
- I use `override` only to widen: the overriding parameter types must be strictly wider than the inherited ones. To replace a declaration at the same types, I declare it again without `override`. A Java-style `override` in the library stops every walk program.
- A `comprises` clause only has to cover every value of the trait. Several bodies can together define an inherited abstract method, if their parameter types lie at or below the method's and together cover them.
- I instantiate a self-typed trait at the extending type itself. The checker refuses anything else; walk runs it (R-893). Inside such a trait, `self` is already an `X`, so no cast is needed.
- I bound every index parameter with `I extends Index`. I index with `ZZ32`, or a tuple of `Index` values, and never directly with a `ZZ64`.
- A value object that holds strings or other reference objects gets its own `=`. I compare tuples of four or more elements part by part (R-923). I keep `SEQV` (`≣`, `===`) apart from `EQV` (`≡`), which works on booleans only.
- I order pairs, triples and lists only where their element types are ordered.

### Static parameters, `where` clauses and sizes (62-79)

- A type parameter that a call does not fix takes its bound, narrowed by the expected type. For a nested call, each overload's parameter type at that position is tried as the expected type in turn.
- Sizes are compared by their written form after numerals are multiplied out, so I write each size product in the same order everywhere.
- I use only the four `where` forms that are built. I do not rely on a conditional extension at run time (R-774). I do not trust the checker with an `extends` under any other `where` (F-255). I do not trust walk to check a method's constraint on a dotted call (R-777, R-1313).

### Numbers (81-113)

- `ZZ32`, `ZZ64`, `NN32`, `NN64`, `ZZ`, `RR32` and `RR64` are sibling value objects. `QQ` is a trait whose values are `Ratio`. None of them can be extended. I declare a program's own number type under `Number`.
- I never write `Int`, `Long`, `Float`, `BigNum` or `UnsignedLong`. In a `typecase` I write `x: Any =>`, and I bind every tuple element as `name: Type`.
- I never write an exponent numeral such as `1.0e-9`, and I file no row for that (R-14). I write the digits out, or I divide, as in `1.0 / 10^9`.
- To get a numeral at a type other than its default, I give the binding a declared type. An untyped binding keeps the default type for good: `x = 0.1` makes `x` an `RR64`, never a `QQ`.
- A program's own number type takes a numeral through a numeral coercion. It takes a folded constant only through a coercion from that constant's default type. Coercions do not chain.
- An expression of numerals alone is folded exactly before the checker runs, so `(0.1 + 0.2 = 0.3)` is `true`. A test of run-time arithmetic needs a variable operand.
- I write lossy conversions out, as `x.asRR64` for a `ZZ64`. A generic call runs at the narrowest type that all its arguments coerce into.
- A numeral can reach a declaration that is strictly more specific: `k(5)` runs `k(x: NN32)` over `k(x: Any)`. It cannot cross between siblings: `f(1.5)` runs the `RR64` declaration, not the `RR32` one. R-1017 breaks this for a generic declaration beside an `NN32` one.
- For checked integer conversions I use the `asZZ32`-style getters. For low-bits conversions I use `narrow`, `widen`, `signed`, `unsigned` and `big`.
- I never call an operator on a `T extends Number`; I declare the function once for each number type. Before comparing a `ZZ64` with an `RR64`, I convert one of them: otherwise `=` answers `false` with no error.
- An integer power answers in its base's type, and a negative exponent raises except at bases 1, -1 and 0. In a program's own `^`, I dispatch on the exponent with a `typecase`, as `powerCount32` does.
- `/` on two integers answers a `QQ`. I truncate with `DIV`. For timing I write `nanoTime() DIV 1000000`.

### Reductions and comprehensions (115-119)

- Walk and the checker can sum in different types (R-1008). I give `SUM`, `PROD`, `BIG MAX` and `BIG MIN` a static argument, a typed local or a function's return type. I do not put a reduction in a top-level variable that walk runs.
- My own reduction without an identity declares `simpleJoin` at `R`, never at `Any`. I do not copy the team's tests.

### Implementation limits (121-123)

- I write every parameter type, also on a method that defines an inherited abstract method and in an object expression. When walk says 'does not define an abstract method declared in type' on an object, I look for an untyped parameter in its trait. I may leave out a return type.

## 2. Passages that would send a worker wrong, read two ways, or use a term the core does not give

| # | Lines | Passage | Problem | Confidence |
|---|---|---|---|---|
| 1 | 7, with 49, 99, 111 | "Where the two paths differ, the difference is a defect, not a rule (P-180)." | Several passages report path differences without calling them defects. In 49, walk runs code without the `Index` bound that the checker refuses. In 99, walk converts by run-time type while the checker chooses statically. In 111, walk runs a `^` body over `AnyIntegral` that the checker refuses. Yet the same kind of case is labelled a Silent defect elsewhere (R-416 at 36, R-893 at 47). Read with the core's "a program that runs under walk can be ill-typed", a worker cannot tell when a "walk runs it, the checker refuses it" case should get a ledger row. Either result is wrong: no rows, or a row for every ill-typed walk program. One sentence would settle it, for example: "Walk checks no static types until the switch-over, so a static type error that only the checker finds is not a path difference." | high |
| 2 | 3 | "A sentence without one states a fact of the tree. Build on it." | Many sentences without a P-N describe one path's defect: walk's `Any` for an untyped parameter (123), R-1425 (19), R-342 (32). "Build on it" invites a worker to rely on that behaviour. The text should say that a fact describing a departure is a defect to work around, not a base to build on. | medium |
| 3 | 3, with 15-17, 38, 49 | P-N attached to a sentence | Each paragraph opens with a bold sentence that carries the P-N, and the sentences after it carry none. By the sentence-level rule they are facts of the tree, to be cited to code. A worker could just as well cite them to the paragraph's P-N. The rule does not say whether a P-N covers its whole paragraph. | medium |
| 4 | 17 | The P-152 example, `o[\T\](x: P[\T\], ...)` beside `o[\T\](x: Q[\T\], ...)` | The example does not say why it needs the whole tuple. `P[\T\] excludes { Q[\T\] }` covers only equal instantiations. It is the `Box[\T\]` position that excludes the pairs where the two `T`s differ. A reader takes "P excludes Q" as enough on its own, and will write pairs without the second position. One clause would fix it. | medium |
| 5 | 19 | "Beside a trait of the same component, walk refuses it at load." | The passage does not say what walk does when the trait is in another component that is not the library. The Silent defect names only `FortressLibrary` (R-1425), so a worker cannot tell whether walk catches the case between two of the program's own components. | medium |
| 6 | 38 | "An `override` in a trait also overrides in every type below it." | Two readings. Either the override's replacement holds for every subtype, or an `override` in a trait also replaces declarations that the subtypes make. The passage also never says what overriding does to dispatch: calls at the inherited, narrower types now run the override. "`override` widens" leaves the worker to guess that. | medium |
| 7 | 64 | P-48/P-51: narrowing by the call's expected type | By line 3 this rule holds on both paths, but walk has no static types. If walk does not narrow by the expected type (`takesBox64(mk())`), the paths differ, and nothing here flags it. The pointer goes only to `compiler.md`, "The checker's gaps". The core (line 134) also states only "takes its bound", without the narrowing. | medium |
| 8 | 85 | `(first, ZZ32) =>` is refused, but `(x, k: ZZ32) =>` is accepted at check and at load | Until one sees that the second arm mixes a bare name with a typed element, the two read as contradicting each other. Also, the `typecase` rules sit under "Numbers", where a worker looking for `typecase` will not find them. "Arm" and "clause" both name the same thing. | medium |
| 9 | 97 | "A negated numeral, as `-3`, is the type's prefix `-` on the coercion's result for `3`." | This is stated only for a program's own number type. A worker cannot tell whether a lone `-3` is folded for the built-in types. That decides `u: NN32 = -3`, and the `ZZ64` minimum written as `-9223372036854775808`, which fails if the positive numeral converts first. | medium |
| 10 | 117 | R-1008 | The passage gives no remedy. "Without a written static argument" only hints that writing one avoids the difference. "Under walk, a top-level variable stops the load" does not say which top-level variable: one initialised by such a reduction? | medium |
| 11 | 5 | Papers/ against the revised `Specification/`; "Do not copy its examples that ... marks 'Not allowed'" | When a revised passage of `Specification/` disagrees with `Papers/`, the passage does not say which wins: is the revised specification a "later decision"? The sentence also suggests that Working Draft examples without the mark are safe to copy. Many are not: `Int`/`Float`, `x =>` arms, a Java-style `override`, `simpleJoin` at `Any`. The Working Draft is missing from line 5's list of sources that can be "right about the team's walk and wrong here". | low |
| 12 | 26-30 | "if the trait extends `Number`, declare it `excludes { HasRank }`" | The condition suggests that `excludes { HasRank }` works only for a subtype of `Number`. The reason given covers only the `Number` side of the overlap, not the array side. | low |
| 13 | 32 | "loads it with a filled one (R-342)" | Filled with what: the library's entries, or the program's? The worker needs this to know which cache to empty. | low |
| 14 | 49 | "in a generic of your own that runs under walk or is checked against the one library" | This reads as if walk needs the bound, but the next sentence says walk runs without it. The real rule is "always, except against the prelude, which has no `Index`". | low |
| 15 | 99 | "not at a join such as `Number`" | The core (line 134) says that walk instantiates a reduction or comprehension at the join. A worker may carry promotion over to reductions, or the join over to calls. | low |
| 16 | 99 | "both paths stop, 'Ambiguous coercion'" | Stop when: at check and at load, or at run time on walk? | low |
| 17 | 15 | The `ident` example, `Shape` beside `Round` | The example does not say whether `Round` extends `Shape`, so the reader cannot tell which overloading rule makes the pair valid. "At every instantiation that the argument types allow" is also vague: the instantiations of which declaration? | low |
| 18 | 101 | R-1017, `g[\T\](x: T)` beside `g(x: NN32)` | The comparison is against the generic's declared domain (line 15), but this passage does not say so. A reader who compares against `g[\ZZ32\]` sees no defect, because `NN32` is not below `ZZ32`. | low |
| 19 | 21 | "are duplicates ... Both paths also refuse these" | The passage only implies, through "also", that duplicates are refused. | low |
| 20 | 9 | "write the test as for a row" | The core does not give the form of a test for a ledger row. It only lists "XXX expected failures" among the parts. | low |
| 21 | 51-58 | `≣` (`SEQV`) beside `≡` (`EQV`) | The two glyphs are near-identical in most fonts. One sentence telling the reader to prefer the ASCII `SEQV` or `===` would prevent the slip. | low |
| 22 | various | Terms that neither the core nor the file defines | `typecase` and its "arm" or "clause" (85). "Bodies", meaning concrete declarations (40, 47). "Met with", meaning intersection (42). "Instance" against "instantiation" (73). `Maybe` and `simpleJoin` (119), which are used before any definition. "Walk's load check" (7), which the core mentions only in passing. | low |

## 3. Repair history, or detail that changes no action and prevents no misunderstanding

The file holds almost no repair history: no commits, no "was fixed", no "formerly". Its statements of what the team did differently each change an action ("`Int` does not exist", "do not copy the team's tests"). The candidates for trimming are detail:

| Lines | Passage | Why | Confidence |
|---|---|---|---|
| 95 | The fold's limits: an exponent of at most 4096, exponent times bits at most 65536, `CHOOSE` with `min(k, n-k)` at most 4096 and `n` of at most 64 bits | These matter only to someone testing the fold itself. A pointer to `compiler.md` or the fold's code is enough. The list of what the fold leaves alone does change actions, so keep that. | medium |
| 123 | The path-by-path list of what each path does with an untyped parameter: a function's, an object's method's, an object expression's, a trait method's; the api, and the inherited abstract method | Once "Write every parameter type" is given, these are R-405 detail. Keep the rule, walk's message 'does not define an abstract method declared in type', which helps diagnosis, and the return-type sentence. | medium |
| 85 | "The checker and walk's load accept a bare name beside such an element ... The code generator then stops, and walk stops when the clause runs (R-1418)." | Once every element is bound as `name: Type`, this changes no action. It also causes item 8 above. At most, keep one clause that names R-1418, so that its symptom can be recognised. | low |
| 19 | "If another rule also refuses the function, walk gives that rule's message." | A marginal aid to diagnosis. | low |
| 58 | "A function may be found unequal to another that behaves the same." | No worker would compare functions for equality and rely on the result. | low |
