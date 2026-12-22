# Cold read 2 of the orientation

Read: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md` (the core) and `orientation.md` (128 lines). Nothing else. I did not open the earlier `cold-read.md`, which I saw in the folder's listing. Line numbers are those of `orientation.md`. Every finding comes from the text alone; I ran no program.

## 1. What I would do differently, section by section

### Opening (lines 1-11)

- I treat a sentence with P-N as the curator's rule, and cite the entry. I treat a sentence without one as a fact, and cite code or a test for it.
- I prefer the type papers to the Working Draft, and check that an old example is not marked "Not allowed" in `Specification/` before I copy it.
- I do not take "it runs under walk" or "it compiles" as proof that a program is valid. I do not take walk's refusal as proof that it is invalid either: I look the case up in `interpreter.md` first.
- When the paths differ, I record a defect, not a rule for each path.
- I set `FORTRESS_LIBRARY=one` when I compile to test these rules. Limit: without it the compile checks against the prelude, which has no `QQ`, no `Index`, no `=` over `Any`, and `/` only at `RR64`. I do not repair the prelude.

### Dispatch and overloading (lines 13-32)

- I may overload on static parameters alone. The pair must satisfy the core's overloading rules on declared domains, and the more specific one's return type must be a subtype at each instantiation. Order of declaration means nothing.
- For generic overloads, I check exclusion over the whole parameter tuple: one shared `Box[\T\]` parameter can make two overloads exclude each other.
- I do not write a top-level function or operator that specialises a functional method. I declare a functional method in the subtype, or choose another name. Limit: against `FortressLibrary`'s methods neither path reports it, and the two paths then run different code, so I must check this by eye.
- I do not declare a method both abstract and with a body in one trait. An object that gets an abstract functional method from one trait and its body from another declares the method itself.
- A trait of mine with functional `+`, `-`, `MIN` or `MAX` declares `excludes { Number }`, or `excludes { HasRank }` if it extends `Number`. Or I put the operator in an object.
- I do not trust a second run under walk, or the checker against a library operator, to show a Meet Rule fault.

### Traits and objects (lines 34-60)

- I never extend two instantiations of one generic trait, even though walk runs it.
- I write `override` only where my parameter types are strictly wider than the inherited ones. To replace a method at the same types, I declare it again without `override`.
- I read `comprises` as a cover of the values, not as a list of the direct subtypes.
- In a self-typed trait (no `comprises`, or only `...`, and `X` bounded by the trait at `X`), I return `self` as `X` with no cast.
- I bound an index parameter by `Index`. Only `ZZ32` among the integers is an `Index`; a tuple of `Index` types is one too.
- I do not expect structural `=` from a value object that holds strings, nor from a tuple of four or more. I declare `=`, or compare the parts. I use `EQV` on booleans only, and `SEQV` for strict equivalence.
- I order pairs, triples and lists only where their elements are ordered.

### Static parameters, `where` clauses and sizes (lines 62-79)

- I can leave out a static argument that the expected type fixes. If the nested call does not fit without one, the parameter type of each outer declaration is tried in turn.
- I write a size in one order everywhere, since `s0 s1` and `s1 s0` differ.
- I use only the four `where` forms. I do not rely on a conditional extension at run time, since both runtimes apply it everywhere, nor on walk to refuse a dotted call that breaks a `where` constraint.

### Numbers (lines 81-118)

- I write `ZZ32`, `ZZ64`, `RR64`, `ZZ`, `NN64`, never `Int`, `Long`, `Float`, `BigNum`, `UnsignedLong`. I extend `Number`, never a built-in number type. I write a catch-all arm as `x: Any =>`.
- I write no exponent in a numeral, and `1.0 / 10^9` for a small number.
- At a typed place I write the numeral with no cast; it converts exactly, or with one rounding. At an untyped place I expect `ZZ32`, `ZZ64`, `ZZ` or `RR64`, and that type then stays.
- For my own number type I declare a numeral coercion generic over the numeral's numbers, and also a coercion from the default type of each folded constant that I want to accept.
- I put a variable operand in a test of overflow, rounding or `/`, since numerals alone fold exactly.
- I write a lossy conversion out. I expect a generic call on mixed types to promote, not to join.
- At a call with a numeral beside a typed value, I expect the value's type by the rule, and know that both paths can pick the default instead (R-1628). In a test that needs one overload, I would bind the numeral to a typed variable.
- I choose `asZZ32` and its like to raise on overflow, and `narrow` and its like to keep the low bits.
- I call no operator on a `T extends Number`; I write one function for each number type.
- I use `DIV` for integer division, `asRR64` on each `ZZ64` before `/`, and a float or `QQ` base for a negative exponent.

### Reductions and comprehensions (lines 120-124)

- I would write the static argument, or bind the result to a typed local, when a reduction's value goes to a method's return, a field, an assignment or a top-level variable. The text does not say this; I derived it (finding 12).
- I declare `simpleJoin` at `R`, not `Any`, in a reduction without an identity, and do not copy the team's tests there.

### Implementation limits (lines 126-128)

- I write every parameter type. The rest of the paragraph changes nothing that I do, except its last sentence, on the inferred return type.

## 2. Passages that send a worker wrong, read two ways, or use an ungiven term

Confidence is my confidence that the passage would mislead a worker who has only the core.

1. **Lines 95-97 against the core's phase 5. High.** The core says that the fold gives "a numeral, a quotient of two numerals or a boolean". From that, `b: Byte = 2 + 3` folds to the numeral `5` and takes the numeral coercion. Line 97 says that it does not. Line 93 adds "a coercion from `ZZ32` never takes a numeral", and line 97 then asks for a coercion from `ZZ32`. The text needs one sentence that says a folded constant is not a numeral, and that a program's number type usually needs both coercions.
2. **Line 58, R-923. High.** The passage's rule is that a type without its own `=` uses `SEQV`. By that rule `(s, 1, 2, 3) = (t, 1, 2, 3)` is correctly `false`. The text calls it a defect without the rule that it breaks, which must be that a tuple of any length compares its elements by `=`. State that rule. "On pairs and triples only" also needs "of the tuples".
3. **Line 106, the example `g(n, 5)`. High.** The bold sentence says that a numeral can run a *more specific* declaration than the one that fits its default type. The first example shows the numeral running the declaration that fits its default type, `ZZ32`. So the example after "So" does not show the rule. It belongs to line 101, as the case where no declaration takes the value's type.
4. **Line 106, several reachable declarations. Medium.** With `k(x: NN32)`, `k(x: ZZ64)` and `k(x: Any)`, the coercion reaches two declarations below the one that fits. The text does not say whether `k(5)` stops with "Ambiguous coercion" or falls back to `Any`.
5. **Line 64 against the core. Medium to high.** The opening says that a rule holds on both paths unless it names one, so `takesBox64(mk())` should work under walk. The core says that walk uses a declared type only for reductions and comprehensions, and that other cases get `Bottom`. The passage points only to `compiler.md`. A worker cannot tell whether walk runs this example. "Expected type" is not defined in the core or here, and "narrowed by" has no worked meaning. The text also does not say what happens if two declarations of `f` succeed.
6. **Line 24 against line 40. Medium to high.** Line 24 refuses an object that inherits an abstract functional method and its body from two traits. Line 40 says that bodies define an inherited abstract method where they cover it, and does not say whether an inherited body counts. Is the case of line 24 allowed for a dotted method? The word "functional" suggests so, but nothing says it.
7. **Line 49, "in a generic of your own that runs under walk". Medium.** The next sentence says that walk runs the code without the bound. So is the bound needed for a program that only walk runs? Nor is it said what to write for a program that must also compile against the prelude, which has no `Index`.
8. **Line 99, "Walk converts a value other than a numeral by its run-time type; the checker chooses statically." Medium.** The paths differ here, and line 7 calls every difference a defect (P-180). The sentence has no row and no defect mark. A worker cannot tell whether to file it, build on it, or ignore it.
9. **Line 32, "two operators" and "a filled cache". Medium.** Does the escape on the second run hold only for operators, or for every overloaded function? Which cache must be filled: the program's entry, or the library's? The text gives no action. A worker who tests such a refusal needs to know that the test must run with an emptied cache.
10. **Line 19, a functional method in another component of the program. Medium.** The text gives the same component (walk refuses) and `FortressLibrary` (walk loads). The case between them, a trait that the program imports from its own api, is open. "The checker refuses" has the same gap.
11. **Line 38, "also overrides in every type below it" and "To replace one at its own parameter types". Medium.** The first can mean that subtypes inherit the replacement, or that the `override` beats a narrower declaration that a subtype makes. In the second, "its own" can be the inherited declaration or the new one. The case of narrower types without `override`, which adds an overload, is not given.
12. **Line 122, no action and no rule. Medium.** The text describes R-1008 but does not say which path is right, nor what to write. Say that the rule is the place's expected type, and that a written static argument or a typed local avoids the defect, if that is so. "At some declared types" should be "at some places", since the type `RR64` is the same in each case.
13. **"Elsewhere" in lines 91, 93, 95 and 106. Medium.** Line 91 uses it for a place that fixes no type. Line 93 uses it for a use of a static argument in a coercion's body. Line 106 uses it for a call that line 101 does not settle. Line 91 lists `Any` as a default place, and line 106 sends `k(5)` past `k(x: Any)` to `k(x: NN32)`. A reader who stops at line 91 predicts `k(x: Any)`.
14. **Line 97, "A negated numeral, as `-3`, is the type's prefix `-`". Medium.** The paragraph is about a program's own type, but the sentence does not say so. Line 95 folds arithmetic operators, so at a built-in type `-3` should fold. Read alone, the sentence says that `-2147483648` at `ZZ32` negates an out-of-range numeral.
15. **Line 3, how far a P-N reaches. Medium.** "A sentence that gives a POSITIONS entry states a rule", and one without states a fact. Most entries stand in a bold lead sentence, and the sentences after it carry the rule's conditions with no entry. By the letter, "Coercions do not chain" (line 93) and "the clause need not name each direct subtype" (line 40) are facts of the tree, and may not be cited to POSITIONS. Line 19's rule cites the specification, a third kind that line 3 does not name.
16. **Line 17, the example gives no reason. Medium to low.** `P[\A\]` and `Q[\B\]` need not exclude each other. The pair is valid because the shared `Box[\T\]` forces one `T`. The reader must work this out, and "Two instantiations of a generic type share no value" does not say that it is the step.
17. **Line 26, `h(self): ZZ32` in `S` beside `h(x: String): ZZ32`. Medium to low.** Line 55 calls a string a reference object, and the core calls an object a leaf. So a reader takes `String` for an object, which excludes a trait that it does not extend, and expects no overlap. Say that `String` is a trait that a type can extend with `S`, if that is the reason. "Functional operator" is also not a term of the core; it says "functional method".
18. **Line 68, a `where` form outside the four. Medium to low.** The text says what the checker does with an `extends` entry under one. It does not say what either path does with any other unbuilt form: refuse it, or ignore it. The second form gives no syntax and does not say which conditions it allows.
19. **Line 91, a bounded type parameter. Low to medium.** The list has "an unbounded type parameter". What a numeral takes at `T extends Integral[\T\]` is not given.
20. **Line 95, juxtaposition. Low to medium.** "The arithmetic operators" may or may not hold juxtaposition, which the core calls an operator that multiplies numbers and concatenates strings. So it is open whether `2 3` and `"a" "b"` fold. Only `||` is named for strings.
21. **Line 108, the small integer types. Low to medium.** The core lists `ZZ8`, `ZZ16`, `NN8` and `NN16`. The text gives no getter into them, and does not say whether `narrow` takes them. Calling `big` a low-bits function also reads oddly, since it loses nothing.
22. **Line 85, "arm" and "clause". Low.** Both words name one alternative of a `typecase`, which the core does not introduce. The core uses "clause form" for reductions. The two sentences on a bare name (refused beside a type, accepted beside `name: Type`) need two readings.
23. **Line 9 and line 87, R-14. Low.** Line 9 says that a row holds a defect or an undecided case. Line 87 cites R-14 for a design of the specification, which is neither.
24. **Line 58, the "So" before `V(s) = V(t)`. Low.** It follows two sentences on `EQV` and string literals, but its reason is the list of lines 53 to 56. Move it up, or move the `EQV` sentence down.
25. **Line 87, "a sibling of the number types". Low.** It leaves open whether `Numeral` lies under `Number`, and so what an overload over `Number` does with a numeral. Line 91 answers the second only.

## 3. History, or detail that changes no action and prevents no misunderstanding

I found no plain repair history. The candidates are details:

1. **Line 128, from "Walk gives a function's untyped parameter the type `Any`" to "These differences between the paths are defects (R-405)". High.** After "Write every parameter type", no reader needs what each path does with an untyped one. Keep the first sentence, the exception for the exported api, R-405 in a few words, and the last sentence.
2. **Line 95, the limits of the fold (4096, 65536, `min(k, n - k)`, 64 bits). Medium.** They change an action only for a huge constant. "It leaves a very large power or `CHOOSE` to run time" would do, with a pointer.
3. **Line 85, the last two sentences (a bare name beside a typed element, R-1418). Medium.** "Bind each element as `name: Type`" already gives the action. The row would serve who meets the stop.
4. **Line 116, from "In a number type that a program declares" to the end. Medium.** It serves only who writes `^` for a new number type. It fits `library.md`, beside the form of the numeral coercion.
5. **Line 19, "If another rule also refuses the function, walk gives that rule's message." Medium.** It matters only to who writes the test of this refusal.
6. **Line 118, the `nanoTime` sentences. Low.** They prevent a real mistake in a timing program, but one example, `nanoTime() DIV 1000000`, is enough.
7. **Line 124, "The library lifts their elements to `Maybe[\R\]` inside the reduction". Low.** The caller sees `R` either way. The second half, that `BIG MAX` still answers `R`, is the useful part.
8. **Line 87, the meaning of `n`, `m`, `r` and `v`. Low.** Only who writes a numeral coercion needs it, and line 93 sends that reader to `library.md`.

Everything else passed both questions.
