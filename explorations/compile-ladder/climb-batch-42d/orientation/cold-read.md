# Cold read of the orientation

Read: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md` (the core) and `orientation.md` beside this file. Nothing else was opened, so no claim here was checked against the code, the specification or the record. Lines (L) are lines of `orientation.md`. A percentage is my confidence that the passage would mislead a worker or be read two ways.

## 1. What I would do differently, by section

### Opening (L1-11)

Rule, as I understood it:

- The type papers win over the Working Draft, and `Specification/` is revised to follow them. I would not copy an example from `Specification-1.0-frozen/` that `Specification/` marks "Not allowed".
- A path that departs from a rule has a defect, and so does a difference between the paths. I would record or fix it, not describe it as a rule.
- "It runs under walk" or "the checker accepts it" no longer counts for me as proof that a program is valid. If walk refuses a program, I look up the case in `interpreter.md` before I change the program or walk.

Limits: the rules hold for the one library. A plain `fortress compile` uses the prelude, which lacks `QQ`, `Index`, `=` over `Any`, and `/` except at `RR64`. I would not repair the prelude.

### Dispatch and overloading (L13-32)

Rule, as I understood it:

- Overloads may differ only in their static parameters. The most specific runs, in any order of declaration.
- I would never write a top-level function more specific than a functional method of the same name. I would make it a functional method of the subtype, or rename it.
- I would not leave an object to combine an abstract functional method from one trait with its body from another. The object declares the method itself.
- A trait of mine with its own `+`, `-`, `MIN` or `MAX` gets `excludes { Number }`. If it extends `Number`, it gets `excludes { HasRank }`. Otherwise the operator goes into an object.

Limits: beside a functional method of `FortressLibrary`, neither path reports the first mistake, and the paths then run different code. Walk reports a broken Meet Rule or Return Type Rule only on the run that analyses the pair, so a clean second run proves nothing. The checker misses such a pair where one operator is the library's.

### Traits and objects (L34-60)

Rule, as I understood it:

- I would not write `override` as in Java. It is only for a declaration with wider parameter types than the inherited one. At the same parameter types I declare the method again, with no modifier.
- I would write no cast for `self` in a self-typed trait.
- I would bound an index parameter by `Index`. I pass `ZZ32`, or a tuple of `ZZ32`, as the index.
- I would give a value object its own `=` if it holds a string or any other reference object. The default compares such a field by identity.
- I would use `=` on tuples of strings only for pairs and triples.

Limits: walk runs a type that extends two instantiations of one trait, or that extends `T[\A\]` without being an `A`. Only the checker catches these.

### Static parameters, `where` clauses and sizes (L62-79)

Rule, as I understood it:

- A type parameter that the arguments do not fix takes its bound, narrowed by the expected type.
- I would write sizes in one order everywhere, because `s0 s1` and `s1 s0` are different sizes.
- I would use only the four `where` forms listed.

Limits: a conditional extension holds statically but not at run time, where it applies at every instantiation. So I would not let dispatch depend on it. Walk does not enforce a method's `T extends SomeTrait` constraint on a dotted call.

### Numbers (L81-115)

This section changes the most in how I would work. Rule, as I understood it:

- No `Int`, `Long`, `Float`, `BigNum` or `UnsignedLong`, no `1.0e-9`, and no type that extends `ZZ32` or its siblings.
- A numeral converts exactly at a typed place. `x = 0.1` makes an `RR64` that no longer converts to `QQ`.
- `/` on integers is a fraction. I write `DIV` to truncate, and `asRR64` before I divide `ZZ64` values as floats.
- A test of run-time arithmetic needs a variable operand, because numerals alone fold.
- `10^(-k)` raises. I write `1.0 / 10^k`.
- My own number type needs a coercion generic over the numeral. It also needs one from `ZZ32` (or `QQ`) for folded constants.
- `T extends Number` gives me no arithmetic. I write one overload for each number type.
- I never compare a `ZZ64` with an `RR64` by `=`: it answers `false` with no error.

Limits: beside a `ZZ64`, the numeral `7` should be a `ZZ64`, but both paths still choose a `ZZ32` declaration where there is one (R-1628). Beside a generic `g[\T\]`, a numeral does not reach `g(x: NN32)` yet (R-1017).

### Reductions and comprehensions (L117-121)

Rule, as I understood it:

- I would not rely on the declared type of a method, a field, an assignment or a top-level variable to set the type of a `SUM` under walk. I would bind the sum to a typed local variable, or write the static argument. The text implies both remedies but states neither.
- A reduction with no identity extends `AssociativeReduction[\R\]`, with `simpleJoin` from `R` to `R`, never at `Any`.

Limit: this concerns only `SUM`, `PROD`, `BIG MAX` and `BIG MIN` without a written static argument.

### Implementation limits (L123-125)

Rule, as I understood it: I write a type on every parameter of every declaration, object expressions included, and rely on no inference.

Limit: some forms do take the type from an api or an inherited method, differently on each path. R-405 records that, so I would file no row.

## 2. Passages that mislead, read two ways, or use a term the core does not give

### Likely to send a worker wrong

1. **L95, the default of a folded constant that is whole (85%).** "A quotient that is not whole defaults to `QQ`, or to `RR64` where any numeral in the expression has a radix point." The text does not settle:
   - `x = 1.5 + 1.5`, or L87's `6.02 TIMES 10^23` in an untyped binding. The value is whole and a numeral has a radix point. Is it an integer or an `RR64`?
   - `x = 4/2`. L95 implies a `ZZ32`, but L115 says "`/` on two integers answers a `QQ`".
   - `x = 0.1 + 0.2`, which is not a quotient.

   State the default for every result, whole or not, with and without a radix point, and make L115 except folded expressions.
2. **L103, second sentence (80%).** "The same holds where only a declaration over a wider type, such as `Any`, takes the numeral at the value's type." I needed several readings, and I am not sure of the one I kept: for `n: ZZ64`, `f(n, 7)` runs `f(a: ZZ64, b: NN32)` beside `f(a: ZZ64, b: Any)`. An example would fix it. The passage also does not say what happens when the numeral reaches two such declarations, as `k(x: NN32)` and `k(x: ZZ64)` beside `k(x: Any)`. For R-1017 it does not say what the rule gives; I infer `g(x: NN32)`.
3. **L3, "A sentence without one states a fact of the tree. Build on it." (75%)** Many sentences without a P-number state defects: L85 (R-1418), L119 (R-1008), and L125, which ends "These differences between the paths are defects (R-405)". Taken literally, I may build on walk's giving an untyped parameter the type `Any`. Say "Build on it, unless the passage calls it a defect".
4. **L7 with L49 and L113, whether walk's missing static check is a defect (75%).** L7: "Where the two paths differ, the difference is a defect". L49: "walk runs the code, since it checks no static types, but the checker refuses it". L113: "Walk runs such a body, and the compiled checker refuses it". Neither has a row, while R-416 and R-893 are rows of the same kind. The core says that walk will run the checker after the switch-over. One worker would file a row for every ill-typed program that walk runs, and another none. State the exception, or its absence.
5. **L119, no rule and no remedy (70%).** The passage gives the difference between the paths, but not which one is right, nor what to write. Add the remedy: a written static argument, with its form (the core shows only `SUM[j <- 0#n] f(j)`), or a typed local variable. "A top-level variable stops the load" does not say why it stops, or whether that is the same overflow.
6. **L101, a numeral that does not fit the type of the value beside it (65%).** For `s: ZZ32`, is `s + 3000000000` refused, by L89's "refuses ... a numeral out of the type's range", or is it `ZZ64`'s sum, by analogy with L99's `1.0 s`? The rule for `1.0 s` is one paragraph earlier and is worded as an exception to "Ambiguous coercion". L101 also does not cover two values of different types beside one numeral.
7. **L64, which paths (65%).** L3 says a rule holds on both paths unless it names one. The core says that under walk a parameter whose bound names itself "stays open, and every value passes it", and that walk has no static types. The detail is in `compiler.md`. I cannot tell whether `takesBox64(mk())` runs under walk. "One declaration at a time" also does not say which wins if two fit.
8. **L36, the scope of "the exclusion rule" (60%).** The core gives that name to "no type may extend two instantiations of one generic trait". A reader can also take it as a breach of `excludes {A, B}`. The passage does not say whether walk refuses an object that extends two traits that exclude each other.
9. **L40 against L24 (60%).** L24 refuses an object that takes an abstract functional method from one trait and its body from another. L40 says that bodies define an inherited abstract method where they cover its parameter types, with no word on where the bodies must stand. For a dotted method, I cannot tell whether a body inherited from another trait defines it.
10. **L32, the missing action (60%).** The defect depends on the caches, but the passage does not say to use a fresh or private caches folder when I check for these refusals, or when I test one. L26's "or walk refuses the program at load" is also true only on that first run. A worker whose program loads will conclude that the `excludes` clause is not needed.
11. **L95 against L97, "at a number type" (60%).** L95 says that a constant "converts as a numeral does at a number type". L97 says that at a program's own number type it does not. Write "at a built-in number type" in L95.

### Reads two ways, with less harm

12. **L101, `x = 0.1` (60%).** Here it is a comparison, and in L91 the same text is a binding. L95 uses parentheses for a comparison; do the same here.
13. **L11, how to observe a rule on the compiled path (55%).** The passage does not say outright that a compiled check of these rules needs `FORTRESS_LIBRARY=one`. It also does not say what a plain compile does with `a / b` for `ZZ32` values, given that the prelude has `/` only at `RR64`. It may be refused, or it may silently give a float where L115 promises a `QQ`.
14. **L19, components other than `FortressLibrary` (55%).** Walk refuses "beside a trait of the same component", and both paths accept beside `FortressLibrary`. The case between, a trait imported from my own or another library component, is not given for either path.
15. **L26, `h(self): ZZ32` in a trait `S` beside `h(x: String): ZZ32` (55%).** The refusal needs a type that can be both an `S` and a `String`. L55 calls a string a reference object, and the core says that an object is a leaf, so I would expect the two to exclude each other. Say why they do not, or use another type. "An abstract functional method is such an overload" also has no clear antecedent; I read "an abstract functional method counts as an overload too".
16. **L58, R-923 (55%).** The bullet at L54 says that a tuple compares element by element under `SEQV`, so `false` looks correct for a tuple of four. The rule that it breaks is not stated: presumably that a tuple's `=` uses its elements' `=`.
17. **L99, "Walk converts a value other than a numeral by its run-time type; the checker chooses statically" (55%).** This is a difference between the paths, so a defect by L7, but it is stated as normal and has no row.
18. **L111, generic arithmetic (55%).** "Declare such a function once for each number type" reads as the only way. The core says that the algebra is self-typed traits, such as `AdditiveGroup[\T\]` with `+`. Say whether `T extends AdditiveGroup[\T\]` is a way to write it.
19. **L38, `self` in an `override` (50%).** For a functional method, `self` is a parameter, and its type is narrower in the subtype. Then the inherited parameter types can never all be "strictly narrower". I assume that `self` does not count.
20. **L97, `-3` (50%).** `-3` is an expression of numerals alone, so by L95 it folds, but here it is the type's own prefix `-`. The reader cannot tell which holds for `-3 + 1` or `-1/2` at a program's own type.
21. **L68, the `where` forms that are not built (50%).** Only one of them, an `extends` entry, has its behaviour stated (F-255). Are the others refused or ignored?
22. **L105, the 8-bit and 16-bit types (50%).** The core lists `ZZ8`, `ZZ16`, `NN8` and `NN16`. Neither the getters nor the low-bits functions given here reach them.
23. **L5, P-26 as the answer to every conflict (50%).** The core sends a conflict between two of the team's sources to exploring unless a decision settles it. P-26, "the later decision wins", could be read as settling every conflict that can be dated, for example the library against the specification. Say how far it reaches.
24. **L125, function expressions (45%).** "A declaration's parameter" leaves open whether `fn x => ...` needs a type.
25. **L17, the example (45%).** It shows that the pair is valid, but not why the whole tuple matters. One clause would do: at different `T`, `P` and `Q` need not exclude each other, but the two `Box` types do.

### Terms that the core does not give

- `typecase` and its "arm" (L85, L113). The rules for its arms also stand under "Numbers", where a worker who writes a `typecase` over other types will not look (65%).
- `...` as the content of a `comprises` clause (L44) (60%).
- "Functional operator" (L26): I read an operator declared as a functional method (40%).
- "Object expression" (L125) (40%).
- `BIG //` (L121), named only as "the string reduction" (35%).
- "Expected type" (L64 and later): known from Scala, but walk has no static types, so its meaning under walk is unclear (35%).
- "Equivalent parameter types" (L21): the same types, or types that hold the same values? (35%)

## 3. Passages that change no action and prevent no misunderstanding

I found no repair history: no batch names, dates or accounts of past fixes. These are detail:

1. **L125, from "Walk gives a function's untyped parameter" to "declared in type'".** The action is in the bold sentence. The five cases describe defects that R-405 holds. Keep the bold sentence, "the two paths differ where you omit one (R-405)", and the last sentence on return types.
2. **L95, the limits of the fold** (4096, 65536, 64 bits, `min(k, n - k)`). A worker who writes Fortress needs only that a very large power or `CHOOSE` is left to run time. A worker who edits the fold will read its code.
3. **L87, the parameters `n`, `m`, `r` and `v`.** They matter only to the author of a numeral coercion, so they belong at L93, or in `library.md` with the form. For everyone else, "a numeral has a type of its own, and no numeral value exists at run time" is enough.
4. **L113, from "In a number type that a program declares" to the end.** It serves only someone who declares `^` on their own number type. It fits `library.md`, beside the form of a program's own number type.
5. **L121, "The library lifts their elements to `Maybe[\R\]` inside the reduction".** The useful half is that `BIG MAX` still answers `R`.
6. **L19, "If another rule also refuses the function, walk gives that rule's message."** It helps only a test that asserts the message.
7. **L56, "a function may be found unequal to another that behaves the same."** No one would expect otherwise.
8. **L119, in part.** The core already says which declared types walk uses for a reduction. The new content is the overflow example and the missing remedy (part 2, item 5).
9. **L60, and L40's second bold sentence.** Each is a rule in one line and a pointer. L60 is enough as it stands. L40's needs the pointed-to text before I could act on it.

Passages that look like detail and that I would keep: the list of the team's type names (L85), the `1.0e-9` passage (L87), "A test of run-time arithmetic needs a variable operand" (L95), the `nanoTime()` example (L115), and "Do not copy the team's tests" (L121). Each stops a mistake that I would have made.

## Aside: the core

In `SKILL.md`, "Fortress as a language", the bullet "Traits and objects, no classes" starts on the same line as the end of "Functional methods" ("... of the same name.- **Traits and objects"). It needs a line break.
