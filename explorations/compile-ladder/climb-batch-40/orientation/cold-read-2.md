# Cold read 2: `climb-batch-40/orientation/orientation.md`

Reader: a new worker who read `CLAUDE.md`, the core of the `fortress-repo` skill (`.claude/skills/fortress-repo/SKILL.md`) and the orientation file, and nothing else. Line numbers are those of `orientation.md` as read.

## 1. What I would do differently, section by section

### Preamble (lines 1-11)

- I would treat my training, the team's old notes and tests, and the Working Draft (`Specification-1.0-frozen/`) as possibly wrong for this tree. Where they disagree, the type papers win, and `Specification/` is being revised to follow the papers (P-26). I would not copy any Working Draft example that `Specification/` marks "Not allowed" (P-97).
- I would cite a sentence that names a P-N as a decision of the curator. I would cite a sentence without one by the code or a test that shows it, never by a P-N.
- I would treat any difference between the paths, and any departure from a rule here, as a defect. I would record it or fix it as `tests-writing.md` says (P-180). I would not take one path's acceptance as proof that a program is valid. When walk refuses a program, I would look up `interpreter.md`, "What walk checks", before I changed the program or walk.
- I would read R-N and F-N as known defects. I would test an F-N defect the same way as an R-N row. "Silent defect" means that at least one path gives no error.
- I would expect the compiled path to show these rules only with `FORTRESS_LIBRARY=one`. Under the prelude it lacks `QQ`, `Index`, `=` over `Any` and integer `/`. I would never fix those gaps in the prelude.
- Limit: the preamble does not say which library the harness's compiled runs use (item 3 below).

### Dispatch and overloading (lines 13-32)

- Overloads may differ only in their static parameters. Specificity is judged on declared domains, and the most specific declaration runs whatever the order of declaration. That is not first-match as in Scala or Haskell (P-45).
- Two generic overloads can be told apart by exclusion read over the whole tuple of parameter types (P-152).
- I would never declare a top-level function narrower than a functional method of the same name, even in one component. I would make it a functional method of the subtype or rename it. I would not trust walk's acceptance, or the checker's acceptance next to a `FortressLibrary` method (R-1385, R-1425).
- Moving `self` to another position does not make a new overload; the two are duplicates. An object that gets an abstract method from one trait and its body from another must declare the method itself (P-149).
- A trait of my own that declares `+`, `-`, `MIN` or `MAX` needs one of three fixes: `excludes { Number }`; or `excludes { HasRank }` if it extends `Number`; or the operator declared in an object (P-160).
- Limit: walk shows the Meet Rule refusal only with an empty cache (R-342). The checker misses it against library operators (R-918). So neither path confirms a fix by itself (item 5).

### Traits and objects (lines 34-60)

- I would check the exclusion rule with the compiled checker, because walk runs violations (R-416).
- I would use `override` only to widen the parameter types of an inherited declaration. To replace a declaration at the same parameter types, I would redeclare it without `override`. A Java-style `override` in the library stops every walk program.
- A `comprises` clause need not name every direct subtype (P-60). Several bodies can together define one abstract method if they cover its domain (P-147).
- In a self-typed trait, `self` is `T[\X\]` intersected with `X`. So no cast is needed, and walk does not catch a type that extends `T[\A\]` without being an `A` (P-146, R-893).
- I would bound every index parameter `I extends Index`. Only `ZZ32` among the integer types is an `Index`, and a tuple of indices is one index (P-156).
- For a value object without its own `=`, `=` is `SEQV`: strings compare by identity and floats by their bits. I would give such objects an `=`, or compare their parts. `≡` works only on booleans (P-168).
- Tuples longer than three that contain strings compare `false` (R-923).
- Pairs, triples and lists are ordered only where their element types are (P-154).

### Static parameters, `where` clauses and sizes (lines 62-78)

- I would expect the call's expected type to narrow a type parameter that the call leaves unfixed, one declaration at a time (P-48, P-51).
- I would write size products in one consistent order, because `s0 s1` is not `s1 s0` (P-55).
- I would use only the three built `where` forms (P-151).
- I would not rely on a conditional extension at run time. Walk and the compiled runtime apply it at every instantiation (R-774), and the checker reads other `where`-guarded `extends` entries as unconditional (F-255).
- I would not rely on walk to enforce a method's `where` condition (R-777, R-1313).
- Limit: the section does not say whether walk follows P-48 and P-51 (item 9).

### Numbers (lines 80-112)

- Names: I would write `ZZ32`, `ZZ64`, `RR64`, `ZZ` and `NN64`, never `Int`, `Long`, `Float`, `BigNum` or `UnsignedLong`.
- `typecase` arms: I would type every arm and every tuple element (`x: Any =>`, `(n: ZZ32, s: String) =>`) (R-1418).
- Number types of my own: I would never try to extend one of the seven number objects. I would declare my own number type below `Number`.
- Numerals: I would never write an exponent in a numeral. A numeral converts exactly where a typed place fixes its type (one rounding into the floats). Elsewhere it takes its default (`ZZ32`, `ZZ64`, `ZZ` or `RR64`), and that default sticks to the variable.
- Constant folding: an expression of numerals alone folds exactly, so a test of run-time arithmetic needs a variable operand. A number type of my own needs a numeral coercion for a literal, and a coercion from the default type for a folded constant (P-173, P-174, P-176).
- Conversions: I would write lossy conversions out (`asRR64`). A generic call promotes to the narrowest common coercion target (P-59, P-74).
- Integer conversion: I would use `asZZ32` and the other `as` getters for checked conversion, and `narrow`, `widen`, `signed`, `unsigned` and `big` for low bits (P-161).
- Generic number code: generic code over `Number` can call nothing, so I would write one function per number type (P-165).
- Equality across number types: `ZZ64 = RR64` is silently `false`.
- Powers: an integer power keeps its base's type and raises at a negative exponent (P-153). For a fraction I would write `2.0^(-1)`.
- Division: integer `/` answers a `QQ`. I would use `DIV` to truncate, and `asRR64` on `ZZ64` operands to get a float.
- Limit: under the prelude, `/` exists only at `RR64` and `QQ` is undeclared (line 11).

### Reductions and comprehensions (lines 114-118)

- I would expect `SUM`, `PROD`, `BIG MAX` and `BIG MIN` without a static argument to sum in different types on the two paths, except at a local variable or a function return (R-1008).
- If I write a reduction without an identity, I would declare `simpleJoin` at `R`, never at `Any`.
- Limit: no workaround is given for R-1008 (item 12).

### Implementation limits (lines 120-124)

- I would write a type on every parameter, including the methods of object expressions. Missing parameter types are where the paths differ (R-405).
- I would avoid implicit strided subscripts `[:b:c]` under walk (R-609).

## 2. Passages that send a worker wrong, read two ways, or use a term the core does not give

1. **Lines 3 and 7, with the core: "a rule holds on both paths unless it names one" against "where the two paths differ, the difference is a defect, not a rule (P-180)".** Confidence: high that this reads two ways.
   - The file states several path differences without an R-N, and does not say whether they are defects:
     - line 49: walk runs a generic without the `Index` bound, which the checker refuses;
     - line 98: walk converts by run-time type, while the checker chooses statically;
     - line 64: P-48 and P-51 under walk (item 9).
   - The core says that a program that runs under walk can be ill-typed, and that walk switches its type check off until the switch-over (P-12).
   - So a worker cannot tell whether "walk accepts what the checker refuses" is a defect to record under P-180, or the expected state before the switch-over. A worker can go wrong in both directions: filing a ledger row for every ill-typed program that walk runs, or ignoring a real defect.
   - Fix: say once that walk's missing static check is not itself a defect, and mark every other path difference with its R-N.

2. **Line 3: "A sentence that names a POSITIONS entry (P-N) states a decision … A sentence without one states a fact of the tree."** Confidence: medium-high.
   - Most rules here open with a bold sentence that carries a P-N, then go on in sentences without one: lines 86-90, 92, 47, 49. Under this sentence-level rule, those sentences are "facts of the tree", cited by code. Read as one paragraph, they are the decision. A worker cannot tell which citation is wanted.
   - Some sentences without a P-N are neither facts nor decisions but instructions ("Do not fix them in the prelude", "Write every parameter type").
   - Fix: make the rule per paragraph, or per bold lead sentence.

3. **Line 11: the prelude's gaps.** Confidence: medium.
   - The passage says what the prelude lacks and not to fix it there. It does not say which library the harness and gate use for compiled runs.
   - A worker who writes a test of `/`, `QQ`, `Index` or `=` over `Any` and sees it fail on the compiled path may record a prelude gap as a defect. Or they may "fix" it in the prelude, which line 11 forbids, without knowing what to do instead (skip the compiled path? mark it `XXX`?).

4. **Line 17: "Two instantiations of a generic type share no value."** Confidence: medium.
   - The sentence needs "distinct". Read literally, `Box[\T\]` shares no value with `Box[\T\]`.
   - The example does not show why the whole tuple matters. At equal `T`, the `P`/`Q` exclusion alone decides. The point is the case of unequal `T`'s, where the `Box` positions exclude, and the text never says so. A worker cannot apply the rule from the example alone.

5. **Lines 26-32: "Do one of these, or walk refuses the program at load".** Confidence: medium.
   - The refusal happens only with an empty cache (R-342), and the checker accepts the clash against a library operator (R-918). So a worker who checks a fix on a warm cache, or with `fortress compile`, sees no error with or without the fix.
   - "an empty cache" and "a filled one" name no cache: the program's entry, the library's entries, `interpreter_cache/`, or a private caches folder?
   - Fix: say how to see the refusal.

6. **Line 38: "`override` widens."** Confidence: medium-high that this reads two ways.
   - The passage says when the keyword is valid, but not what a call then runs. Line 15 says the most specific declaration runs. For an argument in the inherited, narrower domain, that would be the inherited declaration, which contradicts "overrides".
   - Either the override hides the inherited declaration over its domain, or it only adds a wider overload. The passage should say which.

7. **Line 49: "Write `I extends Index` … in a generic of your own that runs under walk or is checked against the one library."** Confidence: medium.
   - "Runs under walk" is an odd trigger, since the next sentence says walk ignores the bound.
   - The case the passage leaves out is the one that bites: a generic compiled today without `FORTRESS_LIBRARY=one`. The prelude declares no `Index` (line 11), so the bound cannot be written there.
   - The passage should say what to write for a program that must compile against the prelude, or say that such a program must use the one library.

8. **Line 84: "A tuple arm reads each bare name as a type too" against "The checker and walk's load accept a bare name beside such an element, as `x` in `(x, k: ZZ32) =>`".** Confidence: medium.
   - The two sentences contradict each other unless the first holds only when no element is typed. The action, to type every element, is clear, so the impact is low.

9. **Line 64: P-48 and P-51 under walk.** Confidence: medium.
   - The preamble makes this rule hold on both paths. The core says that under walk an unfixed parameter takes its bound, stays open, or gets `Bottom`, and the reference given is `compiler.md`.
   - A worker cannot tell whether walk instantiates `mk()` at `ZZ64` in `takesBox64(mk())`, or whether walk's failure to do so is a defect to record.

10. **Line 94 against line 96: does the fold cover a prefix `-` on a lone numeral?** Confidence: medium-low.
    - Line 94 says the fold covers "the arithmetic operators". Line 96 says `-3` is the type's prefix `-` applied to the coercion's result for `3`, which means no fold. If `-3` folded, `b: Byte = -3` would need a coercion from `ZZ32`, by the rule just above it.
    - The same question decides whether `u: NN32 = -3` is refused statically or raises when it runs.

11. **Line 98: "Walk converts a value other than a numeral by its run-time type; the checker chooses statically."** Confidence: medium.
    - This is a path difference stated as a plain fact (see item 1). The passage does not say whether the two choices can give different results, and if they can, which result is right.

12. **Line 116: R-1008.** Confidence: medium-low.
    - The workaround is only implied by "without a written static argument", and its syntax is not shown (`SUM[\RR64\][j <- …]`?).
    - "The checker sums in `RR64`": the checker runs nothing. The passage means the compiled program.

13. **Line 122: "The rule covers an object expression's method: walk follows it, and the compiled checker refuses it."** Confidence: high that this reads two ways; impact low.
    - "The rule" could be "write every parameter type", or "take the type from the inherited abstract method". "It" could be the rule or the untyped parameter.
    - One reading: walk gives the parameter the abstract method's type, and the checker refuses the parameter. Another reading: both paths refuse it.

14. **Line 82: "No type can extend one of the seven."** Confidence: low-medium.
    - `QQ` is a trait and is not among the seven. The passage does not say whether a program's type may extend `QQ`. "Below `Number`" suggests that it may not, but that is never stated.

15. **Line 82 against lines 26-30.** Confidence: low-medium.
    - A program's own number type below `Number` that declares `+`, `-`, `MIN` or `MAX` must also be `excludes { HasRank }`. The Numbers section does not say so. A worker who reads only that section writes a type that walk refuses at load.
    - Both passages cite P-160, but nothing links them.

16. **Lines 26 and 42: "meet" and "met with its parameter".** Confidence: low.
    - The core uses "meet" without defining it. This file uses "met" in one heading and "intersection type" in the body. A reader from Java may not map one to the other.
    - Fix: give "meet (intersection)" once.

17. **Lines 5, 36 and 17: "exclusion rule" and "exclusion".** Confidence: low.
    - "Exclusion rule" here means "no type extends two instantiations of one generic trait". In the passage close by, "exclusion" means the `excludes` relation between parameter types. One word carries two senses.

18. **Lines 53-58: "a value object compares field by field".** Confidence: low.
    - Until the example on line 58, this reads two ways: each field's own `=`, or `SEQV` recursively. Line 58 shows that it is `SEQV`, so an `RR64` field compares by its bits: `V(0.0)` is not `V(-0.0)`, and `V(NaN)` is `V(NaN)`. The bullet could say "by `SEQV`".

19. **Lines 68-72: "Three `where` forms are built".** Confidence: low-medium.
    - The passage does not say what any other form does (refused, ignored, or read as unconditional, as F-255 says for `extends`). It also does not say to avoid other forms.
    - Line 77 (R-774) states the defect but not its consequence: dispatch or a type test on a conditional parent succeeds where the condition fails.

20. **Line 124: R-609.** Confidence: low.
    - No workaround is given (write the lower bound?). Whether the bound `b` is inclusive is not said.

## 3. Repair history, or detail that changes no action and prevents no misunderstanding

I found no repair history: nothing says what changed when, or which batch fixed something.

The following detail fails both of Astra's questions: it changes no action and prevents no misunderstanding.

1. **Line 94: the fold's numeric limits.**
   - The limits are the exponent at most 4096, exponent times base bits at most 65536, `CHOOSE` with `min(k, n - k)` at most 4096, and `n` of at most 64 bits.
   - The action that matters is the last sentence: a test of run-time arithmetic needs a variable operand. The list of operators the fold leaves alone (division by zero, negative integer exponent, `-0.0`) does change expectations, so keep it.
   - Move the thresholds to `library.md` or `interpreter.md`. Confidence: medium.

2. **Line 122: the path-by-path account of untyped parameters.** Confidence: medium.
   - This covers the api declaration, the single inherited abstract method, walk's `Any`, and the trait-method case.
   - Once the rule is "write every parameter type", none of it changes how a worker writes code. It serves only diagnosis of team code. Keep the two messages ("Missing parameter type for", 'does not define an abstract method declared in type') and R-405, and move the rest.

3. **Line 86: the meanings of `n`, `m`, `r` and `v` in the numeral types.** Confidence: low-medium.
   - They are needed only when writing a numeral coercion, and line 92 already sends that worker to `library.md`. Keep "its own type is `NaturalNumeral`/`RadixPointNumeral`, below `Numeral`, with no value at run time".

4. **Line 118: "The library lifts their elements to `Maybe[\R\]` inside the reduction".** Confidence: low.
   - This is the mechanism. What a worker uses is the consequence, that `BIG MAX` answers `R`, and the `simpleJoin` rule.
