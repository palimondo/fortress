# Cold read: climb-batch-40b orientation

Read only `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md` (the core) and `orientation.md`. Line numbers are those of `orientation.md`.

## 1. What I would do differently, section by section

### Preamble (lines 1-11)

- I would take every rule in the file as holding on both paths unless it names a path. A path that departs from a rule has a defect. A difference between walk and the compiled path is a defect, never a rule (P-180). I would record it or fix it as `tests-writing.md`, "How a defect is recorded", says.
- I would read a sentence with a P-N as a decision of the curator, and a sentence without one as a fact of the tree. To cite such a fact, I would cite code or a test, never a POSITIONS entry.
- When the team's sources conflict, I would take the later decision (P-26): `Papers/` over the Working Draft (`Specification-1.0-frozen/`), with `Specification/` being revised to follow the papers. I would never copy a Working Draft example that `Specification/` marks "Not allowed".
- I would distrust a team note, a team test and my own memory of Fortress where they disagree with this file.
- I would not take one path's acceptance of a program as proof that it is valid. When walk refuses a program at load, I would look the case up in `interpreter.md`, "What walk checks", before changing the program or walk.
- A "Silent defect" passage tells me that a passing run proves nothing. I would test a defect cited as F-N the way I test a ledger row, and cite the F entry.
- To check a rule on the compiled path, I would compile with `FORTRESS_LIBRARY=one`. A failure against the prelude (no `QQ`, no `Index`, no `=` over `Any`, `/` only at `RR64`) is a known gap, and I would not fix it in the prelude.
- Limit: where neither this file nor the record settles a case, I would explore.

### Dispatch and overloading (lines 13-32)

- I would allow overloads that differ only in the bounds of their static parameters, and judge them by declared domains: exclusion, specificity and the Meet Rule. The more specific overload's return type must be a subtype of the other's at every instantiation. The most specific overload runs, whatever the textual order: Fortress is not a first-match `match`.
- I would judge exclusion between generic overloads over the whole tuple of parameter types. A shared `Box[\T\]` in another position is what lets `P[\T\] excludes { Q[\T\] }` make the pair valid.
- I would never declare a top-level function more specific than a functional method of the same name, even inside one component. I would make the body a functional method of the subtype, or rename the function. I would watch especially for names of `FortressLibrary` methods, such as `Vector`'s `+`: there neither path refuses, and the two paths run different code (R-1425).
- I would never declare two functional methods with equivalent parameter types, wherever `self` stands. I would never declare one method both abstract and with a body at the same types in one trait. When an object inherits an abstract method from one trait and its body from another, I would declare the method in the object itself, unlike in Scala.
- For a trait of mine that declares its own functional `+`, `-`, `MIN` or `MAX`, I would add `excludes { Number }`, or `excludes { HasRank }` if the trait extends `Number`, or I would move the operator into an object.
- I would test walk's refusal with an empty cache (R-342). I would not count on the checker to catch a clash with a library operator (R-918).

### Traits and objects (lines 34-60)

- I would check the exclusion rule with the compiled checker, never with walk (R-416).
- I would write `override` only to widen the parameter types. To replace a method at its own types, I would redeclare it without `override`. I would never put a Java-style `override` into the library, because it stops every walk program.
- A `comprises` clause need not list every direct subtype. Several bodies at narrower types can together define one abstract method.
- In a self-typed trait, `self` is `T[\X\]` met with `X`, so no cast is needed. I would not let a type extend `T[\A\]` unless it is an `A`: the checker refuses it, and walk runs it (R-893).
- I would bound every index parameter `I extends Index`, except when compiling against the prelude. Of the integer types, only `ZZ32` is an index type, so I would convert other integers with `asZZ32`. `m[i, j]` passes one tuple index.
- I would never use `=` on a type that declares none and expect structural equality. There `=` is `SEQV`: a reference object, a string among them, equals only itself. I would give my value objects an `=`, or compare their parts. I would compare the elements of tuples longer than three one by one (R-923), and use `≡` only on booleans. Two string literals of the same text are one object (P-171).
- Pairs, triples and lists are ordered only where their element types are ordered.

### Static parameters, `where` clauses and sizes (lines 62-78)

- An unfixed type parameter takes its bound, narrowed by the call's expected type (P-48). When no overload of `f` applies to `f(g(x))`, `g(x)` is tried against each overload's parameter type in turn (P-51).
- In size expressions, only numerals fold: `2 3` is `6`, but `s0 s1` is not `s1 s0`. So I would write symbolic products in one consistent order.
- I would use only the three built `where` forms (P-151). I would not rely on conditional extension being conditional at run time (R-774), on the checker rejecting other `where`-guarded `extends` entries (F-255), or on walk enforcing a method's condition on a dotted call (R-777, R-1313).

### Numbers (lines 80-112)

- I would never extend `ZZ32`, `ZZ64`, `ZZ`, `NN32`, `NN64`, `RR32` or `RR64`. I would put my own number types below `Number`.
- I would translate the team's names: `Int` to `ZZ32`, `Long` to `ZZ64`, `Float` to `RR64`, `BigNum` to `ZZ`, `UnsignedLong` to `NN64`.
- In a `typecase` arm, I would type every binder: `x: Any =>` and `(n: ZZ32, s: String) =>`. I would never write a bare name in an arm (R-1418).
- I would write numerals without exponents. A numeral converts exactly at a typed place: a binding, an assignment, a field, a parameter or a return type, with one rounding into the float types. Elsewhere it takes its default (`ZZ32`, `ZZ64`, `ZZ`, or `RR64` for a numeral with a radix point), and that default sticks: after `x = 0.1`, `x` is an `RR64`.
- For my own number type, I would declare a numeral coercion, generic over `NaturalNumeral` or `RadixPointNumeral`. I would also declare coercions from `ZZ32` and `QQ`, for folded constants, and a prefix `-`, for negated numerals.
- An expression of numerals alone folds exactly before the checker runs: `(0.1 + 0.2 = 0.3)` is `true`, and `2147483647 + 1` does not overflow. So I would give every test of run-time arithmetic a variable operand.
- I would write each lossy conversion out, as `asRR64` on a `ZZ64`. Promotion picks the narrowest common coercion target. Ambiguous coercions stop both paths, unless one candidate takes the numerals at their default type.
- A numeral can select a strictly narrower overload through its coercion: `k(5)` runs `k(x: NN32)` beside `k(x: Any)`. It does not reach past a generic overload (R-1017).
- For integer conversions, `x.asZZ32` and the other getters are checked and raise `IntegerOverflow`. `narrow`, `widen`, `signed`, `unsigned` and `big` keep the low bits and never raise.
- I would write a separate overload for each number type instead of generic code over `T extends Number`.
- I would never trust `=` between numbers of different types unless a coercion links them. Otherwise `=` is `SEQV` and answers `false` silently.
- An integer power answers the base's type, and a negative exponent raises except for bases 1 and -1, so I would write `2.0^(-1)`. `/` on two integers gives a `QQ`. I would use `DIV` to truncate toward zero, and `asRR64` or a float operand to get a float.

### Reductions and comprehensions (lines 114-118)

- Where the result type of `SUM`, `PROD`, `BIG MAX` or `BIG MIN` matters, I would write its static argument or assign it to a typed local variable. Walk and the checker disagree in methods, fields, assignments and top-level variables (R-1008).
- A user reduction without an identity extends `AssociativeReduction[\R\]`, with `simpleJoin` declared at `R`, never at `Any`. I would not copy the team's tests, which declare it at `Any`.

### Implementation limits (lines 120-124)

- I would write every parameter type: of functions, of object and trait methods, and of methods in object expressions. A return type may be omitted.
- I would always write the lower bound of a strided subscript, as `[0:3:2]`, because walk counts an implicit lower bound from the wrong end (R-609).

## 2. Passages that would send a worker wrong, read two ways, or use an undefined term

1. **Lines 3 and 7: "A rule holds on both paths unless it names one" against "Where the two paths differ, the difference is a defect, not a rule (P-180)".** Both cannot hold for a rule that names one path. Line 98 is an example: "Walk converts a value other than a numeral by its run-time type; the checker chooses statically" (P-59, P-74) states a difference between the paths as a rule. Under P-180, that same difference is a defect. Line 49 is another ("Walk checks no static types, so it runs the code without the bound. The checker refuses it"). A worker cannot tell whether to record such a difference as a defect. Confidence: high.
2. **Line 3: scope of a P-N.** A bold paragraph opens with a P-N, and the sentences after it carry none. For example, line 15: "The most specific declaration runs, whatever the order", and lines 102-106 under P-161. By the line 3 convention, those later sentences are facts of the tree, to be cited from code. Read naturally, they belong to the decision. A worker will cite them either way. Confidence: medium-high.
3. **Line 122: "The rule covers an object expression's method: walk follows it, and the compiled checker refuses it."** The two uses of "it" and "the rule" each have two candidate antecedents: the bold rule "Write every parameter type", or the rule about taking the type from the inherited abstract method. Taken one way, walk requires the type, which contradicts the sentence before. Taken the other way, walk infers the type and the checker refuses the untyped parameter. Confidence: high.
4. **Line 17, P-152: the example does not show what "read over the whole tuple" means.** Nothing says that `Box[\T\]` in the second position is what forces the two declarations' `T` to be equal, so that `P[\T\] excludes { Q[\T\] }` suffices. "Two instantiations of a generic type share no value" is the key premise, but it reads as a separate fact. Without that link, a worker cannot apply the rule to a new case. Confidence: medium.
5. **Line 15: the relation between `Shape` and `Round` is not given in the `ident` example.** It is not said that `Round` extends `Shape`. The example's validity depends on that relation (strictly more specific, or excluding). Line 15 also says "at every instantiation that the argument types allow", without saying whose instantiation: one declaration's, or both at a common argument type. Confidence: medium.
6. **Lines 19-20: who refuses a too-specific top-level function inside one component?** Only "the checker refuses" is said. The silent defect then says that beside a `FortressLibrary` method "walk loads such a function". That implies walk refuses it otherwise, but the text never says so. A worker cannot tell whether a walk-only test reproduces the rule. Confidence: medium.
7. **Line 64, P-48 and P-51: does this hold on walk?** By the line 3 convention, it holds on both paths. But walk has no static types, the core says that under walk an unfixed parameter takes its bound, and line 64 points to `compiler.md`, "The checker's gaps", for detail. Under walk, `takesBox64(mk())` may well instantiate at the bound. A worker cannot tell whether that is a defect to record or expected behaviour. Confidence: medium.
8. **Line 116, R-1008: it does not say which path is correct.** The text gives the checker's behaviour, citing `library.md`, and walk's, and calls the difference a defect. It never says that the expected type of the place is the rule and that walk's reach is too narrow. The core (SKILL.md, Static parameters) states walk's behaviour as plain fact. A worker could "fix" the checker to match walk. Confidence: medium.
9. **Line 5, P-26: how far does "later decision wins" reach?** The core's "When to explore" sends a conflict between the team's sources to exploring unless a decision settles it. Line 5 can be read as settling every dated conflict, papers over specification, so that no exploring is needed. It can also be read as covering only the papers against the Working Draft. Two more gaps: line 5 does not say what wins when `Specification/`, mid-revision, disagrees with a paper, and the "therefore" relies on dates that the line never gives. Confidence: medium.
10. **Line 90: is the left operand of an operator a "receiver"?** Numerals take their default type at "a receiver". Line 108 says `u = 0` is `true` for a zero `u: NN32`. If the first operand of a functional operator counts as a receiver, `0 = u` defaults `0` to `ZZ32`. `ZZ32` and `NN32` are not linked by an exact coercion, so `0 = u` would be `SEQV` and `false`. If it counts as an argument, `0` converts. The text supports both readings. Confidence: medium-low.
11. **Line 88: "exactly into the integer types" for a non-integral numeral.** The text does not say what `k: ZZ32 = 1.5` does: refused, or truncated. Only out-of-range numerals and numerals that round to infinity are named as refused. The `1.0 s` example on line 98 implies that `1.0` can coerce to `ZZ32`, which is a surprise the text leaves implicit. Confidence: medium-low.
12. **Line 26: "A program's trait with its own functional operator of these".** It is not said whether every parameter type overlaps. Does `opr +(self, other: Foo)` with an unrelated `Foo` also need the fix? The overlap the text names is "a type can extend both the trait and `Number`". That argues for every case, but a worker may assume that only `Number`-like operands are affected. Confidence: low-medium.
13. **Line 49: "in a generic of your own that runs under walk or is checked against the one library".** This reads as a limit on when to write the bound. The real limit is the reverse: under the prelude `Index` does not exist (line 11). The sentence "Walk checks no static types, so it runs the code without the bound" could also be read as permission to leave the bound out for walk-only code. Confidence: low-medium.
14. **Line 92: the static arguments "convert as a numeral does where it stands ... and [are] a `ZZ` where nothing fixes a type."** The second clause contradicts the numeral default of line 90 (`ZZ32`). That is intended, but "as a numeral does" invites applying the line 90 default. Confidence: low-medium.
15. **Line 118: what `BIG MAX` over an empty generator answers.** The elements are lifted to `Maybe[\R\]` and the result "still answers `R`". The empty case is the one that a worker will meet, and it is not given. Confidence: low-medium.
16. **Terms that the core does not give.** None is fatal.
    - "Working Draft" (line 5): defined one sentence after its first use.
    - "`...`" in a `comprises` clause (line 44): never explained.
    - "`where`-clause variable" (lines 70 and 72): used before the third form shows one.
    - "typecase" (line 84) and "object expression" (line 122): Fortress constructs the core never names.
    - "load check" (line 7): the core says only "checks at load".
    - "as for a row" (line 9): this relies on `tests-writing.md`.

    Confidence: medium that a worker stalls on "`...`" and on "object expression". Low for the rest.
17. **Line 82 cites P-160 for "Declare a program's own number type below `Number`".** P-160 was introduced at line 26 as the Meet Rule. A worker who reads only "Numbers" learns that the type goes below `Number`, but not that it then needs `excludes { HasRank }` before it can declare `+`. A cross-reference would close that gap. Confidence: low-medium.
18. **Section title "Implementation limits".** R-609 is a defect, not a limit. Confidence: low (cosmetic).

## 3. Passages that change no action and prevent no misunderstanding (Astra's two questions)

I found no repair history: no passage tells how or when something was fixed. Several passages are detail beyond what an action needs.

- **Line 94: the fold's thresholds.** The power limits (exponent at most 4096, exponent times bits at most 65536), the `CHOOSE` limits (4096, 64 bits), and the full list of operators and cases the fold leaves alone (wrapping, saturating, bitwise, shifts, `-0.0`). The action is already carried by "a test of run-time arithmetic needs a variable operand", and the misunderstanding is prevented by the `2147483647 + 1` and `0.1 + 0.2` examples. Confidence: medium.
- **Line 122: walk's mechanics for untyped parameters.** The sentences "Walk gives a function's untyped parameter the type `Any` ... Under walk, a trait's method's untyped parameter stays `Any` ... The rule covers an object expression's method ..." can go. Given the bold rule, only the error text 'does not define an abstract method declared in type' helps a worker, since it lets them recognise the cause. Keep the error text and R-405, and cut the rest. This would also remove item 3 of section 2. Confidence: medium.
- **Line 60: "Pairs, triples and lists are ordered only where their element types are (P-154)."** This is how Scala and Haskell behave already, so it corrects no assumption from a known language. It points to `library.md` without giving a rule a worker can apply. Keep it only if the team's Fortress ordered them unconditionally, and then say so. Confidence: low-medium.
- **Line 56: "a function may be found unequal to another that behaves the same."** No worker expects otherwise. Confidence: low.
- **Line 38: "An `override` in a trait also overrides in every type below it."** This is what inheritance already implies. Confidence: low.
- **Line 118: "The library lifts their elements to `Maybe[\R\]` inside the reduction".** This is a mechanism. The action, `simpleJoin` at `R`, stands without it. It earns its place only if the empty-generator result is added (section 2, item 15). Confidence: low.
- **Line 11: the list of what the prelude lacks.** "no `QQ`, no `Index` and no `=` over `Any` ... `/` only at `RR64`" duplicates `compiler.md`, which the same paragraph cites. It does help a worker recognise a prelude failure on sight, so this is borderline. Confidence: low.
