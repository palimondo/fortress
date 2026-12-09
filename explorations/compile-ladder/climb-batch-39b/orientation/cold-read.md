# Cold read: `climb-batch-39b/orientation/orientation.md`

Read: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md` (the core), and the orientation. Nothing else opened. Line numbers (L) are the orientation's.

## 1. What I would do differently, section by section

### Preamble (L1-11)

- Cite a sentence that names a P-N as the curator's decision. Build on an untagged sentence as a fact of the tree, but do not cite it as a decision.
- Where the Working Draft (`Specification-1.0-frozen/`) and `Papers/` disagree, follow the papers (P-26). Copy no Working Draft example that `Specification/` marks "Not allowed" (P-97).
- Distrust a team test, a team note and my own training about the team's walk.
- Where walk and the compiled path differ, take neither as the rule: the difference is a defect, recorded or fixed by `tests-writing.md` (P-180). A program that one path accepts is not shown valid. Walk's load check also refuses valid programs, so before I change code to get past it, I look the case up in `interpreter.md`, "What walk checks".
- Check a rule on the compiled path with `FORTRESS_LIBRARY=one`. A plain compile checks against the prelude, which lacks `QQ`, `Index`, `=` over `Any`, `/` except at `RR64`, and some conversions and powers. Never fix the prelude.
- Limit: P-26 ranks the Working Draft against the papers only. It does not rank `Specification/` against `Papers/`.

### Dispatch and overloading (L13-30)

- I may overload generics that differ only in their bounds (P-45). I check the core's three overloading conditions on declared domains, and the return type at each instance that the arguments allow. Declaration order never matters.
- Declare no two functional methods whose parameter types are equivalent with `self` in different positions. Declare no method both abstract and with a body at the same types in one trait. In an object that inherits an abstract functional method from one trait and its body from another, declare the method again (P-149).
- Give any trait of mine that declares its own functional `+`, `-`, `MIN` or `MAX` the clause `excludes { Number }`. If it extends `Number`, give it `excludes { HasRank }` instead, or put the operator in an object. Otherwise walk refuses it at load ("fails the Meet Rule"). A clean compile proves nothing here (R-918), so I test it under walk.
- Limits: only the four operators named. I cannot state P-152.

### Traits and objects (L32-58)

- Test the exclusion rule on the checker only, because walk runs a type that breaks it (R-416).
- Use `override` only to widen: it overrides an inherited declaration whose parameter types are strictly narrower. To replace a declaration at the same types, declare it again without `override`. Never write a Java-style `override`, above all in the library, where under walk it stops every program.
- In a self-typed trait, use `self` as `X` without a cast. A type that extends `T[\A\]` must itself be an `A`. The checker enforces this; walk does not (R-893).
- Bound each index parameter as `I extends Index`, except against the prelude. Index only with `ZZ32`, and convert other integers first. `m[i, j]` passes one index, a tuple.
- For a value object with string or other reference fields, declare `=` or compare the parts. `≣`, `SEQV` and `===` are strict equivalence; `≡` is for booleans only. Compare no tuple of four or more with `=` (R-923). Default equality compares floats by their bits.
- Use no `<` on pairs, triples or lists whose element types are not ordered (P-154).
- I cannot state P-60 or P-147 (see part 2).

### Static parameters, `where` clauses and sizes (L60-76)

- Expect `outer(inner())` to instantiate a generic `inner` at `outer`'s parameter type when no declaration of `outer` applies as written (P-48, P-51).
- Write each size product in one order throughout, because `s0 s1` is not `s1 s0` (P-55).
- Use only the three built `where` forms (P-151). Rely on none of these: a conditional extension at run time (walk and the runtime apply it at every instance, R-774); the checker for an `extends` under any other `where` (F-255); walk enforcing a method's condition on a dotted call (R-777, R-1313).

### Numbers (L78-110)

- Write `ZZ32`, `ZZ64`, `RR64`, `ZZ` and `NN64` for `Int`, `Long`, `Float`, `BigNum` and `UnsignedLong`. Write a catch-all `typecase` arm as `x: Any =>`. Check that every name in a tuple arm names a type (R-1064).
- Extend no library number type. My own number type extends `Number`. It takes numerals through a numeral coercion generic over `NaturalNumeral[\n, r, v\]`, and folded constants through coercions from `ZZ32` and `QQ`. It needs a prefix `-` for negative numerals.
- Give a numeral a typed place to convert it: exactly into integers and `QQ`, with one rounding into floats. An untyped binding fixes the default (`ZZ32`, `ZZ64` or `ZZ`; `RR64`) for good. Write no `E` exponent.
- Use a variable operand in any test of run-time arithmetic. An expression of numerals alone folds exactly: `0.1 + 0.2 = 0.3` is `true`, and `2147483647 + 1` is a `ZZ64`.
- Write each lossy conversion out, as `asRR64` on a `ZZ64`. Expect a generic call to promote to the narrowest type that all its arguments coerce into, and expect "Ambiguous coercion".
- Pass no numeral to a name that has a generic overload beside a specific one (R-1017).
- For an integer conversion, use the getters (`asZZ32` and the rest), which check, or `narrow`, `widen`, `signed`, `unsigned` and `big`, which keep the low bits. On a `ZZ`, use the getters.
- Write no arithmetic in generic code over `T extends Number`: declare the function once for each number type.
- Compare with `=` no two numbers of types that lack a coercion between them: the answer is `false`, with no error.
- Raise no integer base to a negative exponent. `/` on two integers gives a `QQ`. Truncate with `DIV`. Get a float with `1.0 s`, or with `asRR64` on each `ZZ64` operand.

### Reductions and comprehensions (L112-116)

- Write a static argument on `SUM`, `PROD`, `BIG MAX` or `BIG MIN` whose value goes to a method's return, a field, a top-level variable or an assignment, where walk and the checker sum in different types (R-1008). This action is my inference: the passage does not state it.
- For my own reduction without an identity, extend `AssociativeReduction[\R\]` and declare `simpleJoin` at `R`, never at `Any` or untyped. Copy no team test for it.

### Implementation limits (L118-122)

- Write every parameter type (R-405). A return type may be left out.
- Under walk, write the lower bound of a strided subscript, as `[0:3:2]`, never `[:3:2]` (R-609).

## 2. Passages that would send a worker wrong, read two ways, or use a term the core does not give

1. **L3 with L7 (medium).** L3 calls an untagged sentence "a fact of the tree", and L7 says "a path that departs from a rule here has a defect". So is an untagged bold statement a rule or a description of current behaviour? Examples: "`override` widens" (L36), "`/` on two integers answers a `QQ`" (L110), the `Maybe` lifting (L116). L3 also says not to cite such a sentence as a decision, but not how to cite it. The core allows only the brief, the record or a primary source, so the worker must reproduce the behaviour.
2. **Unmarked path differences (high).** Four passages state a difference between the paths as plain fact, with no row or no "Silent defect" mark:
   - L47: "Walk runs the code without the bound; the checker refuses it."
   - L96: "Walk converts a value other than a numeral by its run-time type; the checker chooses statically."
   - L82: the tuple arm under walk (R-1064).
   - L120: the untyped parameter (R-405).

   L7 (P-180) makes every difference a defect, and L82 and L120 meet L9's definition of a silent defect. A worker who scans for "Silent defect" misses all four, and cannot tell whether L47 and L96 need a row.
3. **L5 (medium).** L5 ranks the papers above the Working Draft, but does not rank them against `Specification/`. Nor does it say whether the "Not allowed" marks in `Specification/` are the team's or the revival's. A worker who meets a paper against `Specification/` may stretch "the papers win" to that case, or assume the reverse.
4. **L7, "Before you change code to pass walk" (medium-low).** The program's code or walk's code? And when walk refuses a valid program, which is a defect, is changing the program an allowed workaround?
5. **L7 against L9 and the core (medium-low).** L7 says "If no rule here decides the case, explore it", and L9 says a ledger row can hold "a case that no rule decides yet". When a row already holds the case, the core's trigger is not met (the record knows the case), but L7 says to explore.
6. **L9, "test it as one with a row" (medium).** Two readings: write the expected-failure test as for a row and cite the F-N, or re-test whether the defect still holds.
7. **L17, P-152, "exclusion is read over the whole tuple of parameter types" (high).** I cannot state the rule or what it changes. Read per position, or jointly with shared type variables?
8. **L38, P-60, "A `comprises` clause speaks of values" (high).** Opaque. It may mean that a type outside the list may extend the trait if it has no values, or that the check is over values and not over declared subtypes. No action follows.
9. **L38, P-147, against L22, P-149 (medium).** "Bodies that together cover an inherited abstract method's parameter types define it" reads as letting a body inherited from another trait define the method, which L22 says both paths refuse. The passage does not say where the covering bodies must be declared.
10. **L62, P-48 and P-51 (medium).** No path is named, so by L3 the rule holds on both. But walk has no static types, and the pointer is to "The checker's gaps". Does `takesBox64(mk())` work under walk today? Under the checker?
11. **L64, P-55 (medium-low).** The decision points to "The checker's gaps", "Sizes:". Is comparison by written form the rule, or a gap to close?
12. **L94 against L92, `-3` (medium-low).** L92's fold covers "the arithmetic operators", and L94 says `-3` is the type's prefix `-` applied to the coercion's result for `3`. Does `-3` fold, so that a program's own type needs a `ZZ32` coercion? At a library type, is `u: NN32 = -3` refused as out of range, or is it `NN32`'s prefix `-`?
13. **L106, "only where a coercion carries one into the other" (low-medium).** The passage does not say which pairs have a coercion (`ZZ32` and `RR64`? `NN32` and `ZZ32`?), so a worker cannot predict `=` between `NN32` and `ZZ32`.
14. **L80, "An object below one of the seven is refused" (low).** The seven are objects, and an object is a leaf (core), so no type can extend them. "An object" suggests that a trait below one might pass.
15. **L36 (low-medium).** "An `override` in a trait also overrides in every type below it": what this changes is not said. "Strictly narrower": at each position, or as a tuple?
16. **L92 against core phase 4 (low-medium).** The core says the fold yields "a numeral, a quotient of two numerals or a boolean". L92 adds `||` of string literals (P-171). One of them is incomplete.
17. **L114, R-1008 (low).** The action is not stated: write a static argument, and in which form? `huge` is not defined. The passage is labelled "Silent defect", yet the failing path, walk, raises `IntegerOverflow`.
18. **L116, "lifts its elements to `Maybe[\R\]`" (low-medium).** A worker may think that `simpleJoin` or the caller must handle `Maybe`. What `BIG MAX` over an empty generator does is not said.
19. **L122 (low).** The action (write the lower bound) is not stated, and the `l:b:c` notation is not given: is the upper bound inclusive, and is `c` the stride?
20. **Terms that neither the core nor the orientation gives:**
    - `...` as a `comprises` list (L42): literal syntax or elision, and what it means (medium-low).
    - "trait constraints" (L68) (low).
    - `||` (L92) and `BIG //` (L116). The core gives juxtaposition as string concatenation, so a worker may read `||` as boolean or (low-medium).
    - "nest" (L24): presumably that one is strictly more specific (low).
    - "expected type" (L62, L88, L114): standard, and defined only by use (low).

## 3. Repair history, or detail that changes no action and prevents no misunderstanding

- No repair history found: no narrative of fixes, batches or commits.
- **L17 and L38 (P-152, P-60, P-147) (medium).** They name a rule without stating it, so as written they change no action. Give the action of each in one sentence, or leave them to `interpreter.md`.
- **L116, first sentence (medium).** The `Maybe` lifting inside the reduction is internal mechanism. The action is `simpleJoin` at `R`, and the sentence may mislead (item 18).
- **L84 (low-medium).** The meanings of `n`, `m`, `r` and `v`, and the `3.125` example, serve only a writer of numeral coercions, whom L90 already sends to `library.md`. Keep the rest: a numeral has a type of its own below `Numeral`, no run-time value and no exponent.
- **L92 (low-medium).** The lists of operators that fold and that do not (`^` up to 4096, `CHOOSE`, `MINMAX`, wrapping, saturating, shifts, `-0.0`). The action is "use a variable operand", and the lists change it only in edge cases.
- **L9, "and that any worker can meet" (low).** A justification; no action.
- **L110, "on both paths" (low).** Restates L3's default.
