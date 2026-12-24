# Cold read of `orientation.md`

I read `CLAUDE.md`, the core (`SKILL.md`) and `orientation.md`, and nothing else. I ran nothing, so each point below is about what the text says to a reader. It is not a claim about the tree. "Line N" is a line of `orientation.md`.

## 1. What I would do differently, by section

### Opening (lines 1-11)

- I would treat a rule here as the norm for both paths, and a path that departs from it as a defect to record or repair. Acceptance by one path would not prove a program valid.
- I would rank the sources: the team's later decision over its earlier one, so the type papers over the Working Draft. I would copy no example marked "Not allowed", and trust no old note, team test or Java or Scala habit against a rule here.
- If walk refused a program, I would look in `interpreter.md`, "What walk checks", before I changed either.
- I would cite P-N only for a sentence that carries it, and otherwise the code or a test.
- Limit: the rules hold for the one library. A plain `fortress compile` reads the prelude, which has no `QQ`, no `Index`, no `=` over `Any`, and `/` only at `RR64`. I would not repair the prelude.

### Dispatch and overloading (lines 13-32)

- I would write generic overloads that differ only in bounds, and expect the most specific to run whatever their order. The more specific one's return type must be a subtype at every instantiation that the arguments allow.
- I would read exclusion between two generic overloads over the whole tuple: each pair of instantiations must exclude at some position, not always the same one.
- I would never write a top-level function or operator more specific than a functional method of its name. I would put it in the subtype as a functional method, or rename it. Limit: beside a `FortressLibrary` method neither path refuses it, and the two paths run different code.
- I would not declare one method both abstract and with a body in a trait. Where an object gets an abstract functional method and its body from two traits, I would declare the method in the object.
- For a trait of my own with a functional `+`, `-`, `MIN` or `MAX`, I would write `excludes { Number }`. If the trait extends `Number`, I would write `excludes { HasRank }`. Otherwise I would declare the operator in an object.
- I would not trust a walk run on a filled cache to show a break of the Meet Rule or the Return Type Rule, nor the checker where one operator is `FortressLibrary`'s.

### Traits and objects (lines 34-60)

- I would check by eye, or with the compiled checker, that no type extends two instantiations of one generic trait, and that a type which extends `T[\A\]` is an `A`. Walk runs both.
- I would use `override` only to widen parameter types. At equal types I would redeclare without it.
- In a self-typed trait with no `comprises`, or only `comprises { ... }`, I would return `self` as the parameter type, without a cast.
- I would bound an index parameter by `Index`, and index only by `ZZ32` or a tuple of `Index` types.
- I would give a value object its own `=` if it holds strings or other reference objects, because the default is `SEQV`. I would compare tuples of four or more elements part by part (R-923).

### Static parameters, `where` clauses and sizes (lines 62-79)

- I would let an argument call such as `mk()` take its static argument from the parameter that receives it, and otherwise expect the bound.
- I would write equal sizes in the same order: `s0 s1` and `s1 s0` do not match.
- I would use only the four `where` forms. I would not rely on walk or the compiled runtime to respect a conditional extension, nor on walk to refuse a dotted call that breaks a method's constraint.

### Numbers (lines 81-130)

- I would write `ZZ32`, `ZZ64`, `RR64`, `ZZ` and `NN64` for the team's `Int`, `Long`, `Float`, `BigNum` and `UnsignedLong`, and write each `typecase` arm as `name: Type`.
- I would expect a numeral to take the type of the value beside it, left before right, then the declared type, then the default (`ZZ32`, `ZZ64`, `ZZ`, or `RR64` with a radix point). Exceptions: the type cannot hold it, no declaration takes it so, or the declaration takes the two at different types.
- I would expect `10^n` to compute in `ZZ32` even for `n: ZZ64`, so to overflow from `10^10`. I would bind the 10 at `ZZ64` first.
- I would write no `1.0e-9`: `0.000000001` or `1.0 / 10^9`.
- I would give my own number type a numeral coercion for literals, and a coercion from `ZZ32`, `QQ` or `RR64` for folded constants. One does not replace the other.
- I would write lossy conversions out (`x.asRR64` for a `ZZ64`), use `asZZ32` and its kin to raise on overflow, and `narrow` and its kin to keep low bits.
- I would expect `7 / 2` on integers to be a `QQ`, and use `DIV` or a float operand.
- I would add no `=` between two number types, and put nothing on a generic `T extends Number` that needs arithmetic.
- An integer power keeps its base's type and raises at a negative exponent, except for the bases 1 and -1.

### Reductions and comprehensions (lines 132-136)

- In a method's return, a field, an assignment or a top-level variable, I would write the static argument of `SUM`, `PROD`, `BIG MAX` or `BIG MIN`. Walk reads the declared type only for a local variable and for the return of a top-level or local function. The section does not say to do this. I inferred it.
- I would write a reduction without an identity as an extension of `AssociativeReduction[\R\]`, with `simpleJoin` on `R`, and not copy the team's tests that use `Any`.

### Implementation limits (lines 138-140)

- I would write the type of every parameter, always. I may leave out a function's return type, which comes from the single api declaration or the body.

## 2. Passages that mislead, read two ways, or use a term the core does not give

Ordered by the harm that I expect.

1. **Lines 7, 36, 47, 49 and 128: which missing refusals of walk are defects? Confidence: high.** Line 7 says that any difference between the paths is a defect. Lines 36 and 47 call it a defect that walk runs an ill-formed type. Lines 49 and 128 say without that label that walk runs what the checker refuses, "since it checks no static types", and the core says the same of walk in general. So a worker cannot tell when "walk runs it, the checker refuses it" needs a ledger row. State the limit, for example: a type error in a body that walk does not see before the switch-over is not a defect, and a declaration that breaks a rule is.

2. **Lines 26 and 32: "or walk refuses the program at load". Confidence: high.** Line 32 says that every run whose cache holds the library's entries loads such a program, and that the checker accepts it. A tree in use normally holds those entries, so normally nothing refuses the program. A worker who reads line 26, runs walk and sees no refusal concludes that the trait is right. Say at line 26 that only a run that analyses the library refuses it, and what run shows it. Line 32 also says "two operators" and leaves open whether two functions of one name escape in the same way.

3. **Line 24: "an object that inherits an abstract functional method from one trait and its body from another". Confidence: high that it reads two ways.** It also describes the ordinary case: `trait B extends A` gives the body of `A`'s abstract method, and an object extends `B`. Line 40 (P-147) says that such bodies define the method. If the refusal is only for two traits of which neither extends the other, say so. The item also says "functional", and line 23 "one method", so it is open whether dotted methods are covered.

4. **Line 93: which value decides for a numeral. Confidence: high.** Three cases are open:
   - In `f(a, b, 5)`, both values stand on the left. "The value on the numeral's left" suggests the nearest, `b`. "The left one decides" suggests `a`.
   - In `f(s, 5, n)` with `s: String` and `n: ZZ64`, the left value is no number. By line 99 a `String` cannot hold the numeral, so the call runs as with no value beside it. A worker may equally expect `n` to decide. Most function calls mix numbers with other values.
   - In `f(x, 5, n)` with `x: Any`, does `x` block `n`, or is it skipped?

5. **Line 104: `1.0e-9` "does not parse (R-14)", "by the specification's design". Confidence: high.** Line 9 says that a row holds a defect or an undecided case. The sentence says that this is neither. A worker could write an `XXX` test for it, or repair the parser.

6. **Line 101: the third exception is circular. Confidence: medium-high.** "The declaration that the call runs takes the two at different types" needs the call's declaration, which depends on the numeral's type. It is not said how it differs from the second exception, whose example `h(a: ZZ64, b: ZZ32)` also takes the two at different types. The consequence is missing too: `10^n` overflows `ZZ32` at `n = 10`, and it is not said whether `x: ZZ64 = 10^n` changes that.

7. **Line 100: "wider". Confidence: medium-high.** The core uses "a wider type" for one that has a `coerce` from the narrower. Here it seems to mean a supertype, "such as `Any`". For `n: ZZ64`, is `h(a: ZZ, b: ZZ)` "over a wider type"? Say "a supertype".

8. **Line 124: "Declare such a function once for each number type." Confidence: medium-high.** The core names self-typed algebra traits, such as `AdditiveGroup[\T\]` with `+`. A worker could write a dozen copies where `T extends AdditiveGroup[\T\]` serves. Say when that bound is the right one.

9. **Lines 64 and 68: the state of walk. Confidence: medium.** By line 3 both rules hold on both paths. Both send the reader to `compiler.md` alone, and the core says that walk has no static types and gives some calls `Bottom`. It is not said whether `takesBox64(mk())` works under walk.

10. **Line 134: no instruction. Confidence: medium-high.** The passage names the defect but not what to write. Give the form with the static argument, once.

11. **Lines 68-73: `where` forms. Confidence: medium.** The first form, conditional extension, is the only one that a reader cannot picture, because it has no example and the grammar "an `extends` entry under a `where` clause" is not in the core. It is also not said what happens to a form that is not built, except in an `extends` entry: refused, or silently ignored? "Built" also clashes with the second silent defect, by which walk and the compiled runtime ignore the condition.

12. **Line 38: `override`. Confidence: medium.** Three points:
    - "To replace one at its own parameter types": "its" can be the inherited declaration or the new one.
    - `self` differs between a trait and its subtype. Say whether it counts among the parameter types.
    - "An `override` in a trait also overrides in every type below it" can mean that subtypes inherit the replacement, or that it beats a declaration that a subtype writes.

13. **Line 47: "refuses a type that extends `T[\A\]` and is not an `A`". Confidence: medium.** Read literally, it refuses a self-typed trait that extends another, `trait T[\X extends T[\X\]\] extends U[\X\]`, which line 45 allows. Say how the rule treats a self-typed trait.

14. **Line 116: "Walk converts a value other than a numeral by its run-time type; the checker chooses statically." Confidence: medium.** By line 7 this difference is a defect, but the sentence reads as a rule and cites no row. The paragraph also leaves open what `f[\T\](a: T, b: T)` does where no type takes both, as for a `ZZ64` and an `RR64`: a join, or a refusal.

15. **Line 103: "the one that fits the default runs". Confidence: medium.** With `k(x: NN32)` and `k(x: ZZ64)`, no declaration takes `ZZ32` exactly. Does the `ZZ64` one "fit", or is the call ambiguous? Rule 3 (line 91) also says that a numeral with neither takes the default, and this paragraph overrides it for a call. Put this case into the list as its own rule.

16. **Line 89: rule 1 and the core's R-1628. Confidence: medium.** "This holds in every call" stands without the known exception. The core says that `x = 0.1` for `x: RR32 = 0.1` answers `false` on both paths. That is a silent defect, and it belongs here. "The value's type cannot hold the numeral" (line 99) should also say that range counts and exactness does not, or a reader takes `0.1` as something that `RR32` cannot hold.

17. **Line 89: "Beside a value, another argument or operand of its call, it takes". Confidence: medium.** It reads first as a list of three things. Write "Beside a value (another argument or operand of its call)".

18. **Line 85: `typecase`. Confidence: medium.** The core does not introduce the construct, and the text gives neither its form nor a gloss. Five sentences on its arms sit under "Numbers", in a paragraph about type names, where a worker who writes a `typecase` will not look. Move them to a paragraph of their own.

19. **Line 126: only `=` is covered. Confidence: medium.** A worker will want `n < x` for a `ZZ64` and an `RR64`, and cannot tell whether it is exact, refused or rounded.

20. **Line 104: "Both lie below `Numeral`, a sibling of the number types". Confidence: medium.** The core says that the siblings stand under `Number`. Is `Numeral` a subtype of `Number`?

21. **Line 26: the example with `String`. Confidence: low-medium.** `h(self)` in `S` beside `h(x: String)` breaks the Meet Rule only if a type can extend both. A reader who takes `String` for an object, which is a leaf, finds the example wrong. Say that `String` is a trait, if it is.

22. **Line 136: empty generator. Confidence: low-medium.** "`BIG MAX` over a generator still answers `R`" leaves a worker asking what an empty generator gives.

23. **Line 140: scope of "every parameter". Confidence: medium.** "A declaration's parameter" may leave out the parameter of an `fn` expression, and nothing says so. "Object expression" is not in the core, and the paragraph treats it differently from an object.

24. **Lines 118-122: 8-bit and 16-bit types. Confidence: low-medium.** No getter or function is given for a conversion to `ZZ8`, `ZZ16`, `NN8` or `NN16`. A reader cannot tell whether there is none.

25. **Line 106: a radix-point numeral at an integer type. Confidence: low-medium.** The refusals listed are "out of range" and "rounds to an infinity". `n: ZZ32 = 2.0`, `n: ZZ32 = 0.5` and the folded `n: ZZ32 = 7/2` are not decided in words.

26. **Line 104: layout. Confidence: high.** A blank line is missing before "**A coercion takes a numeral at a numeral type", so that rule renders inside the paragraph on calls. Line 95 is an example of rule 1 that stands alone after the text on `Any`.

Terms used without a gloss that the core does not give: "expected type" (lines 64, 108, 134), `typecase` (lines 85, 128), "object expression" (line 140), `...` in a `comprises` clause (line 44), "`where`-clause variable" (line 72), "receiver" (line 108). "Meet" stands in the core, but only line 26 half explains it.

## 3. Passages that hold history, or change no action

1. **Line 112, the limits of the fold.** The bounds 4096, 65536 and 64 bits, and the `CHOOSE` condition, change nothing that a worker writes. One clause does the work: very large powers and `CHOOSE` do not fold. The numbers belong in `compiler.md`. Keep the operators that do not fold, the default types and the two examples.
2. **Line 140, all but the first sentence and the last.** After "Write every parameter type", the case by case account of what each path accepts changes no action. It is a description of R-405. Keep the message 'does not define an abstract method declared in type', if anything, in `interpreter.md`. The section then has one rule, and its title "Implementation limits" promises more.
3. **Line 128, from "In a number type that a program declares".** It helps only a worker who writes `^` for a new number type. Move it to `library.md`, beside `Byte`.
4. **Line 40, `comprises`.** The core already says that every value has a listed type. The new half, that the clause need not name each direct subtype, is one clause. P-147 is a separate rule hidden in the same paragraph, and it has no example.
5. **Line 60.** It states a rule in one line and sends the reader on. It could join line 58.
6. **Line 83, the two refusal messages.** The core says that an object is a leaf, and the messages explain themselves.
7. **Line 19, "If another rule also refuses the function, walk gives that rule's message."** No action follows.
8. **Line 136, "The library lifts their elements to `Maybe[\R\]` inside the reduction".** It is a detail of the implementation. The result type `R` is what a worker needs.
9. **Line 56, on functions.** Little follows from it. It could be "do not compare functions".
10. **Line 36 and the first sentence of line 83** repeat the core. Only the silent defect and the value-object fact are new.

I found no passage that tells the story of a repair. The text states what is, and cites rows and entries for the rest.
