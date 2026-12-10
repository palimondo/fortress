# Cold read 2 of the orientation

Read, and nothing else: `CLAUDE.md`, the core (`.claude/skills/fortress-repo/SKILL.md`) and `explorations/compile-ladder/climb-batch-39d/orientation/orientation.md`. Line numbers below are those of `orientation.md`. Every rule in part 1 is restated from memory of the file, with no source opened; where I extend a rule by my own inference, I say so.

## 1. What I would do differently, section by section

### Preamble (lines 3-11)

- A sentence that names a P-N is a curator's decision: I carry it out and may cite POSITIONS for it. A sentence without one is a fact of the tree: I build on it, and cite the code or a test for it, never POSITIONS.
- Which source wins: the team's later decision (P-26), so `Papers/` and the revised `Specification/` over the Working Draft in `Specification-1.0-frozen/`. I would not copy a Working Draft example that `Specification/` marks "Not allowed" (it breaks the exclusion rule, P-97). The team's old notes and tests, and my own Fortress knowledge, describe the team's walk and can be wrong here.
- A path that breaks a rule of this file has a defect. So does a difference between the two paths (P-180): neither path's behaviour is the rule. Limits: one path accepting a program does not make it valid, and walk's load check refuses some valid programs. So before I change a program or walk over a walk refusal, I look the case up in `interpreter.md`, "What walk checks". I would explore a case that neither this file nor the record settles.
- I would test a defect cited as an F-N entry the same way as a ledger row (R-N), citing the entry. "Silent defect" means at least one path gives no error.
- To check these rules on the compiled path, I would compile with `FORTRESS_LIBRARY=one`. Without it, the checker reads the compiler's prelude, which has no `QQ`, no `Index`, no `=` over `Any`, and `/` only at `RR64`. I would not fix those gaps in the prelude.

### Dispatch and overloading (lines 13-32)

- Overloads may differ only in their static parameters' bounds (P-45). I would apply the core's overloading rules (exclusion, strictly more specific, or a declaration that covers the meet, plus the Return Type Rule) to declared domains: every argument type accepted at some instantiation within the bounds. The more specific declaration's return type must be a subtype at every allowed instantiation. The most specific declaration runs, whatever order the declarations are written in.
- With static parameters, exclusion is judged on the whole tuple of parameter types (P-152). Two instantiations of one generic type share no value, so a shared `Box[\T\]` position helps two overloads exclude each other.
- I would never declare a top-level function more specific than a functional method of the same name, even inside one component. Limit: walk misses this unless both the function and the trait are generic (R-1385), so the checker is the test.
- Two functional methods with equal parameter types are duplicates, wherever `self` stands. A trait must not declare a method both abstract and with a body at the same parameter types. An object that inherits an abstract functional method from one trait and its body from another must declare the method itself (P-149), unlike in Scala.
- If a program's trait declares its own functional `+`, `-`, `MIN` or `MAX`, I would give it `excludes { Number }`, or `excludes { HasRank }` if it extends `Number`, or move the operator into an object (P-160). Otherwise walk refuses the program at load with "fails the Meet Rule". Limit: the checker misses this overlap with the library (R-918), so a clean compile does not clear it. An abstract functional method counts as an overload for the Meet Rule.

### Traits and objects (lines 34-60)

- Walk runs a type that extends two instantiations of one generic trait (R-416), so I would check such a type with the compiler.
- I would write `override` only to widen: its parameter types must be strictly wider than the inherited ones, and its return type a subtype. To replace a method at the same parameter types, I would declare it again without `override`. Limit: both paths refuse an `override` that overrides nothing, so a Java-style `override` in the library stops every walk program.
- A `comprises` clause need not name each direct subtype (P-60). Several bodies implement an inherited abstract method if each lies at or below its parameter types and together they cover them (P-147).
- In a self-typed trait (no `comprises`, or one listing only `...`, and a parameter `X` bounded by `T[\X\]` or by a self-typed parent's `U[\X\]`), `self` has the type `T[\X\]` met with `X`, so I would write no cast (P-146). A type that extends `T[\A\]` must be an `A`. Walk misses a breach (R-893).
- I would bound an index parameter by `Index` (P-156) and convert integer indices to `ZZ32`, the only integer type that is an `Index`. `m[i, j]` passes one tuple index.
- Equality: where no `=` applies, `=` is `SEQV` (P-168). For a value object without its own `=` whose fields hold strings or other reference objects, I would declare an `=` or compare the parts. I would not test this with literals, because two literals of one text are one object (P-171) and would hide the problem. A tuple of four or more elements falls to `SEQV`, so it compares strings by identity (R-923). `≡` and `≢` are for booleans only.
- I would compare pairs, triples and lists with `<` only where their elements are ordered (P-154).

### Static parameters, `where` clauses and sizes (lines 62-78)

- A type parameter that a call leaves open takes its bound. If no declaration then applies, the argument takes each declaration's parameter type at that position as its expected type, one declaration at a time (P-48, P-51), as in `takesBox64(mk())`.
- I would write size products in the same order everywhere. Numeral sizes fold (`2 3` is `6`), but `s0 s1` is not `s1 s0` (P-55).
- I would use only the three built `where` forms (P-151): a conditional extension whose `where` binds no variable and states only `T extends SomeTrait`; a function's or method's condition on its static parameters; a `where` variable in `comprises`. Limits:
  - the checker reads any other `extends ... where` as unconditional (F-255);
  - at run time, both paths apply a conditional extension at every instantiation (R-774), so I would not let dispatch or `typecase` depend on it;
  - walk does not enforce a method's condition on a dotted call (R-777, R-1313), so I would test conditions compiled.

### Numbers (lines 80-112)

- I would write `ZZ32`, `ZZ64`, `RR64`, `ZZ` and `NN64` for the team's `Int`, `Long`, `Float`, `BigNum` and `UnsignedLong`. "X is undefined" signals one of these names.
- I would extend none of the seven number objects. A program's own number type goes below `Number` (P-160). By my own inference from the Dispatch section, it also needs `excludes { HasRank }` if it declares `+`, `-`, `MIN` or `MAX`.
- In `typecase`, I would write the catch-all arm as `x: Any =>` and every tuple element as `name: Type`. A bare name beside a typed element passes the checker but stops the code generator and, at run time, walk (R-1418).
- I would write numerals with no exponent (`1.0E-9` does not parse).
- A numeral at a typed place converts exactly into the integer types and `QQ`, and with one rounding into the floats (P-76, P-172). A typed place is a typed binding, an assignment, a field, a parameter or a declared return type. Out of range, or rounding to an infinity: refused. Elsewhere a numeral takes its default (`ZZ32`, else `ZZ64` or `ZZ`; `RR64` with a radix point), and that default stays with the variable: after `x = 0.1`, `q: QQ = x` is refused.
- For my own number type: a numeral coercion `coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\])`, optionally limited by a `where` clause. A coercion from `ZZ32` takes no numeral, but it does take a folded constant such as `2 + 3`. A negative numeral needs the type's prefix `-`.
- Constant folding happens before both paths run, so a test of run-time arithmetic needs a variable operand. For example, `2147483647 + 1` is a `ZZ64` and `0.1 + 0.2 = 0.3` is `true`.
- Only exact conversions happen implicitly. I would write `x.asRR64` for a `ZZ64`. A generic call promotes to the narrowest type that all its arguments coerce into (P-59, P-74). When several declarations apply only by coercion and none is more specific, the call stops with "Ambiguous coercion", unless one takes the numerals at their default type.
- A numeral runs a more specific declaration that its coercion reaches (P-46): `k(5)` picks `NN32` over `Any`. A generic `g[\T\]` wrongly wins over `g(x: NN32)` on both paths (R-1017).
- Integer conversions: the getters `asZZ32` and the like are checked and raise `IntegerOverflow`. `narrow`, `widen`, `signed`, `unsigned` and `big` keep the low bits. A `ZZ` narrows only through a getter (P-161).
- Code generic over `T extends Number` can call nothing on a `T` (P-165). I would write one function per number type. `=` across number types works only where a coercion carries one into the other. Otherwise it is a silent `false`, as for a `ZZ64` against an `RR64` (and, by my reading, an `NN32` against a `ZZ32`).
- An integer `^` with a negative exponent raises, except for bases 1 and -1 (P-153). For a fraction, I would write `2.0^(-1)` or `(2/3)^(-1)`.
- `/` on two integers gives a `QQ`. I would truncate with `DIV`, and get a float with `(1.0 s) / n` or `asRR64` on each `ZZ64` operand.

### Reductions and comprehensions (lines 114-118)

- For `SUM`, `PROD`, `BIG MAX` or `BIG MIN` with no static argument, walk uses only a typed local's type or a function's declared return type. In a method body, a field, an assignment or a top-level variable, it sums in the elements' type and can overflow where the checker would not (R-1008). By my own inference, I would write the static argument or bind the result to a typed local.
- A reduction of my own without an identity extends `AssociativeReduction[\R\]` and declares `simpleJoin` at `R`, never at `Any`. The team's tests are not a model here.

### Implementation limits (lines 120-124)

- I would write every parameter type. When walk says 'does not define an abstract method declared in type' for an object below a trait, I would read it as an untyped method in that trait.
- I would not use `[:b:c]` under walk (R-609). By my own inference, I would write the lower bound, as in `[0:b:c]`.

## 2. Passages that would send a worker wrong, read two ways, or use a term the core does not give

Ordered by how likely they are to cost a worker time.

1. **Line 94, folded non-whole constants: two readings. Confidence: medium-high.** "A quotient that is not whole stays `n / d` and defaults to `QQ`." The core (phase 4) says a fold yields "a numeral, a quotient of two numerals or a boolean". Nothing says which form a non-whole result with a radix-point operand takes. Under one reading, `x = 1.0 / 3` and `x = 0.1 + 0.2` default to `QQ`. Under the other, they stay radix-point numerals and default to `RR64`. A worker who expects `RR64` and gets `QQ` hits a dispatch failure or a lossy-coercion refusal later, for example in a learning-rate constant. The line should state the default type of a folded result that has a radix-point operand.
2. **Line 51, when `=` falls back to `SEQV`: misleads. Confidence: medium-high.** "Where a type declares no `=`" is narrower than the behaviour that line 108 describes: `ZZ64` and `RR64` both declare `=`, yet `ZZ64 = RR64` is `SEQV`, a silent `false`. A worker who reads only line 51 thinks a type that declares `=` is safe against any argument. The condition should be "where no declared `=` applies to the two arguments".
3. **Line 49, the `Index` bound under walk: two readings. Confidence: medium.** "Write `I extends Index` ... in a generic of your own that runs under walk ... Walk checks no static types, so it runs the code without the bound." The reason given argues against the instruction for walk-only code. The intended rule is probably "write it always, because only the checker catches its absence; code checked against the prelude cannot name `Index`". As written, it reads either way.
4. **Line 96, negated numerals against the fold: two readings. Confidence: medium.** Line 94 says the fold covers "the arithmetic operators", so `-3` looks like a folded constant, which (by line 96's first sentence) reaches a program's own type only through a coercion from `ZZ32`. The last sentence instead says `-3` is "the type's prefix `-` on the coercion's result for `3`". The passage should say whether prefix `-` on a lone numeral is exempt from the fold, and whether that holds only for a program's own types or also for the library's.
5. **Line 64 (P-48) against the core: two readings. Confidence: medium.** By line 3's convention ("A rule holds on both paths unless it names one"), narrowing by the call's expected type holds under walk too. But walk keeps no static types, and the core (line 133) lists walk's own cases (a self-referencing bound stays open, the join, `Bottom`). The pointer goes only to `compiler.md`. The line should say whether walk narrows `mk()` in `takesBox64(mk())`.
6. **Line 38, "An `override` in a trait also overrides in every type below it": two readings. Confidence: medium.** It could mean that the inherited declaration is hidden in every subtype, or that subtypes need not repeat the `override`. The file also never says what overriding does: presumably the inherited, narrower declaration stops running for the arguments that it would have taken. A worker used to Java has no picture of what a widening override achieves.
7. **Line 5, "Do not copy its examples that the revised specification ... marks 'Not allowed'": misleads by implication. Confidence: medium-low.** It suggests that the Working Draft's unmarked examples are safe. Line 49 shows they are not ("Unlike in the Working Draft, a tuple of `Index` types is an `Index`"), and neither are the team's names (line 84). Safer: "Take examples from `Specification/`; copy none from the Working Draft."
8. **Line 108, "Declare such a function once for each number type": may mislead. Confidence: medium-low.** The core says that the algebra is self-typed traits such as `AdditiveGroup[\T\]`. A worker would ask whether generic code bounded by those traits, rather than by `Number`, avoids the duplication. The line seems to rule out generic numeric code altogether. If the number types do extend the algebra traits, it should say to bound by them.
9. **Line 3, "A sentence without one states a fact of the tree": misclassifies. Confidence: medium-low.** Many sentences without a P-N are instructions ("Write every parameter type", "Do not copy the team's tests"). Others elaborate the decision named in their paragraph's bold lead (lines 49 and 82). By the letter, a worker would have to find code to cite for each elaboration of a decision. "The tree" is also not a core term: the core gives "original tree", which includes the revival's edits, so the reading is probably right but not certain.
10. **Line 116, "Silent defect (R-1008)": label misapplied. Confidence: low-medium.** The defective path, walk, raises `IntegerOverflow`. Only the path that behaves correctly is silent. Under line 9's definition the label technically fits, but it suggests the defect hides when it does not. The passage also gives no remedy, such as writing the static argument.
11. **Line 86, "Numeral, a sibling of the number types": two readings. Confidence: low-medium.** The core puts the number types "under `Number`", so "sibling" can be read as `Numeral` lying below `Number`. Line 90, where a numeral at `Number` takes its default, implies that it does not. The line should say "not below `Number`".
12. **Line 11, "The rules hold for the one library": two readings. Confidence: low.** It can be read as "only under the one library", even for library-independent rules such as `override` and dispatch. "The library rules here (`QQ`, `Index`, `=`, `/`) hold for the one library" would be exact.
13. **Line 17, the P-152 example: underexplained. Confidence: low.** The example is valid only because of the `Box[\T\]` position: `P[\A\]` and `Q[\B\]` with `A ≠ B` need not exclude each other. The text leaves that inference to the reader, who may conclude that the example works through `P excludes Q` alone. "Valid where `P[\T\] excludes ...`" also reads like a `where` clause in a file about `where` clauses.
14. **Line 26, the Meet Rule remedies: incomplete. Confidence: low.** They cover a trait's functional operator. It is not said whether a program's top-level `opr +` over its own types also meets the library's array-number operators. The core's own remedy, a declaration that covers the meet, is not listed, nor is the reason it does not apply.
15. **Line 84, `typecase` placed under "Numbers": misplaced, and it leaves a gap. Confidence: low.** The `typecase` rules are not about numbers, and a worker looking for them under Numbers will not find them. `else =>` is not mentioned, so a worker cannot tell whether it still works or must become `x: Any =>`.
16. **Line 88, a radix-point numeral at an integer type: two readings. Confidence: low.** "Exactly into the integer types" leaves open whether `n: ZZ32 = 2.0` converts or is refused.
17. **Line 15, "at every instantiation that the argument types allow": two readings. Confidence: low.** It does not say whose instantiations are meant: both declarations', at each argument type in the more specific declaration's domain, is the likely reading.
18. **Line 98, "Walk converts ... by its run-time type; the checker chooses statically": two readings. Confidence: low.** Read against line 7 (P-180), a difference between the paths is a defect. If the two mechanisms can choose differently, this is a defect stated as a rule. If they cannot, the sentence changes no action.

**Terms that neither the core nor the file defines:**
- "object expression" (line 122). Medium-low.
- `comprises` "lists only `...`" (line 45). Low-medium.
- "expected type" (lines 64, 90, 116). Low: standard type-checking usage.
- "meet" (line 26). Low: the core uses it undefined, and line 47's "intersection type" is the same notion, unlinked.
- `typecase` and "arm" (line 84). Low: the examples carry it.
- `Maybe` (line 118). Low.

Terms the file defines adequately: Working Draft (defined one sentence after its first use), declared domain, Meet Rule, `HasRank`, self-typed trait, indexed type, `SEQV`, conditional extension, numeral coercion, place, promotion, low-bits function, `AssociativeReduction`.

## 3. Repair history, and detail that changes no action and prevents no misunderstanding

I found no repair history: no "previously", no batch names, no record of what was fixed when. The contrasts with the team's Fortress and with Java, Scala and Haskell (lines 24, 47, 49, 84, 118) each prevent a misunderstanding, so they stay.

The following details fail both of Astra's questions, or nearly:

1. **Line 94, the fold's thresholds.** "At most 4096 in magnitude and the exponent times the base's bits is at most 65536", the `CHOOSE` bounds (`min(k, n - k)` at most 4096, `n` at most 64 bits) and "a result that can be `-0.0`". They change no action in ordinary work. Keep one line: "a very large constant power or `CHOOSE` may not fold", with a pointer. Confidence: medium.
2. **Line 122, the path-by-path account of untyped parameters.** It covers what walk does with a function's, an object's, a trait's and an object expression's untyped parameter, and what the compiled path does. Once the rule is "write every parameter type", only the walk message 'does not define an abstract method declared in type' helps a worker, by diagnosing team code. The rest could go to `interpreter.md` or `compiler.md` behind R-405. Confidence: medium-low.
3. **Line 86, "`n` counts the digits, `m` those after the point, `r` is the radix, and `v` is ...".** It is needed only to write a numeral coercion with a `where` clause, which `library.md`'s `Byte` example already teaches. "No numeral value exists at run time, so a numeral type has no getters and no `=`" changes no action that I can see. Confidence: low-medium.
4. **Line 5, "and the revival revises `Specification/` to follow them".** This is background. The action, to use `Specification/` and not the Working Draft, is in the next sentences. Confidence: low.
5. **Line 56, "a function may be found unequal to another that behaves the same".** It barely prevents a misunderstanding, since no worker would expect extensional equality on functions. Confidence: low.
6. **Line 116, "and a top-level variable stops the load".** It is a symptom that changes no action beyond the paragraph's own. Confidence: low.
