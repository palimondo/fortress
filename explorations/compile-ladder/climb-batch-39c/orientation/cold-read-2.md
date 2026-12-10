# Cold read 2 of the orientation (climb-batch-39c)

Read, and nothing else: `CLAUDE.md`, the core (`.claude/skills/fortress-repo/SKILL.md`) and `explorations/compile-ladder/climb-batch-39c/orientation/orientation.md`. Line numbers below are the orientation's.

The page is dense but mostly actionable. Its weak points are the preamble's rule that every difference between the paths is a defect, which other sections contradict without saying so, and the folding of numerals for a program's own number type, which contradicts the core.

## 1. What I would do differently, section by section

### Preamble (lines 1-11)

- A sentence that carries a P-N is a decision of the curator. I carry it out and do not argue with it unless I have evidence that the decision did not use. A sentence without one is a fact of the tree. To cite such a fact, I find the code or a test that shows it, or I run a command. I cite neither a P entry nor this page. Limit: the page gives no code or test for its own facts, so every claim I build on still needs a primary source.
- Where the type papers and the Working Draft (`Specification-1.0-frozen/`) disagree, I follow the papers (P-26). I take `Specification/` as the revised text. I do not copy a draft example that `Specification/` marks "Not allowed". Team notes, team tests and my own training can be right about the team's walk and wrong here, so I check them against the tree before I trust them.
- A path that departs from a rule on this page has a defect, and so does any difference between walk and the compiled path (P-180). I record it or fix it as `tests-writing.md` says, and I explore it if the record does not settle it.
- A program that walk accepts is not proven valid. A program that walk refuses is not proven invalid. Before I change the program or walk, I look up the case in `interpreter.md`, "What walk checks".
- An R-N, or an F-N cited in place of a row, is a known defect. I test it as for a row, cite it and do not record it again. "Silent defect" marks a defect that gives no error on at least one path.
- The rules hold for the one library. To test a rule on the compiled path, I compile with `FORTRESS_LIBRARY=one`. A plain compile that fails at `QQ`, `Index`, `=` over `Any` or `/` other than at `RR64` shows a gap in the prelude, not a defect, and I do not fix the prelude.

### Dispatch and overloading

- Overloads may differ in their static parameters alone, as in `ident[\T extends Shape\]` beside `ident[\T extends Round\]` (P-45). I check a pair against the core's overloading rules over the declared domains: every argument type that a declaration accepts at some instantiation within its bounds. The more specific declaration's return type must be a subtype at every instantiation that the arguments allow. The most specific declaration runs, whatever the order in which the declarations are written.
- With static parameters, I read exclusion over the whole tuple of parameter types (P-152). A parameter that shares `T`, such as `b: Box[\T\]`, pins both declarations to one instantiation, and then `P[\T\] excludes { Q[\T\] }` separates them.
- I never declare a top-level function that is more specific than a functional method of the same name, even in the same component. The checker refuses it. Walk runs it unless both the function and the trait are generic (R-1385), so walk's silence proves nothing. Limit: the page does not say what to write instead (see 2.13).
- Two functional methods with equivalent parameter types are duplicates, wherever `self` stands. A trait must not declare one method both abstract and with a body at the same types. An object that gets an abstract functional method from one trait and its body from another must declare the method itself. Both paths refuse otherwise, unlike Scala.
- If a trait of mine declares its own functional `+`, `-`, `MIN` or `MAX`, I declare it `excludes { Number }`. If it extends `Number`, I declare it `excludes { HasRank }` instead. Or I put the operator in an object. Otherwise walk refuses the program at load, "fails the Meet Rule", and the checker misses the clash with the library's operator (R-918). Abstract functional methods count for the Meet Rule. Limit: the page names only these four library operators.

### Traits and objects

- I check the exclusion rule myself, because walk runs a type that extends two instantiations of one generic trait (R-416).
- I write `override` only for a declaration whose parameter types are strictly wider than the inherited ones. To replace an inherited declaration at the same types, I declare it again without `override`. A Java-style `override` overrides nothing and is refused on both paths, and in the library it stops every walk program. An `override` in a trait also overrides in every type below the trait. The overriding return type must be a subtype.
- A `comprises` clause need not list a subtype that lies below a listed type. An inherited abstract method can be defined by several narrower bodies that together cover its parameter types.
- In a self-typed trait, `self` is both `T[\X\]` and `X`, so it needs no cast. A type that extends `T[\A\]` must itself be an `A`. Walk does not check this (R-893).
- Every index parameter of a generic is bounded by `Index` (`I extends Index`). Of the integer types, only `ZZ32` is an `Index`, so I convert other integer indices. `m[i, j]` passes one index, a tuple.
- Where a type declares no `=`, `=` is `SEQV`. So I give each value object of mine its own `=`, or compare its parts. For strict equivalence I use `≣`, `SEQV` or `===`, never `≡`, which works on booleans only. I do not use `=` on tuples of four or more elements that hold computed strings (R-923).
- Pairs, triples and lists are ordered only where their element types are ordered.

### Static parameters, `where` clauses and sizes

- I may leave a call's type argument to the expected type, as in `takesBox64(mk())` (P-48, P-51). Limit: the page does not say whether walk does this (see 2.7).
- I write each product of sizes in the same order everywhere, because `s0 s1` is not `s1 s0`. Products of numerals compute: `2 3` is `6`.
- I use only the three `where` forms that are built.
  - I put no `extends` entry under any other `where` clause: the checker reads it as unconditional (F-255).
  - I do not rely on a conditional extension being conditional at run time (R-774).
  - I do not rely on walk to enforce a method's condition on a dotted call (R-777, R-1313).

### Numbers

- **Types.** No type extends `ZZ32`, `ZZ64`, `ZZ`, `NN32`, `NN64`, `RR32` or `RR64`. `QQ`'s values are `Ratio` objects. A number type of my own goes below `Number`.
- **Names.** I translate the team's `Int`, `Long`, `Float`, `BigNum` and `UnsignedLong` to `ZZ32`, `ZZ64`, `RR64`, `ZZ` and `NN64`.
- **`typecase`.** I write a catch-all arm as `x: Any =>`. In a tuple arm, I check each name myself, because walk lets an undefined name match anything (R-1064).
- **Numerals.**
  - I write no exponents: `1.0E-9` does not parse.
  - At a typed place, a numeral converts exactly, with one rounding into a float type. Elsewhere, including `Any`, `Number` and an untyped binding, it takes its default type: `ZZ32`, else `ZZ64` or `ZZ`, and `RR64` with a radix point. After that, the default is the value's type.
- **My own number type.**
  - It needs a numeral coercion, generic over `[\nat n, nat r, nat v\]`, to take numerals. A `where` clause on the coercion bounds the numerals it takes.
  - It needs a coercion from `ZZ32` (or `QQ`) to take a folded constant, such as `2 + 3` (or `10/20`).
  - It needs a prefix `-` for `-3`.
  - Coercions never chain.
- **Tests of arithmetic.** An expression of numerals alone folds exactly, so a test of run-time arithmetic needs a variable operand. For example, `(0.1 + 0.2 = 0.3)` is `true` and proves nothing.
- **Conversions.**
  - I write each lossy conversion out, as `x.asRR64` for a `ZZ64`. A generic call on mixed integer types runs at the narrowest common type, not at a join.
  - I narrow integers with `asZZ32` and the other getters, which are checked. I use `narrow`, `widen`, `signed`, `unsigned` and `big` only when I want the low bits. A `ZZ` can only be narrowed by a checked getter.
- **Dispatch on a numeral.** A numeral can run a declaration on a strict subtype, as `k(5)` runs `k(x: NN32)` beside `k(x: Any)`. But a generic beside a monomorphic declaration wrongly wins (R-1017).
- **`Number` and `=`.**
  - I write no generic arithmetic over `T extends Number`. Instead, I write one declaration for each number type.
  - I convert before I compare numbers of different types: a `ZZ64` against an equal `RR64` is silently `false`.
- **Powers and division.**
  - `10^(-k)` raises. For a fractional power, I write `2.0^(-1)`.
  - `/` on two integers gives a `QQ`. For a truncating quotient I use `DIV`. For a float quotient I use `(1.0 s) / n` with `ZZ32` operands, or `asRR64` on each `ZZ64` operand.

### Reductions and comprehensions

- For `SUM`, `PROD`, `BIG MAX` and `BIG MIN`, where the type matters, I either write the static argument or bind the result to a typed local variable. Otherwise a method, a field, an assignment or a top-level variable sums in the elements' type under walk, and in the expected type under the checker (R-1008).
- A reduction of my own without an identity extends `AssociativeReduction[\R\]`, with `simpleJoin` at `R`, never at `Any` or untyped. I copy no team test that declares it at `Any`.

### Implementation limits

- I write every parameter type. The compiled checker refuses a missing one unless the api declaration gives it, and inference is not built (R-405). A missing return type comes from the api declaration, else from the body.
- Under walk, I write a lower bound on a strided subscript, as `[0:b:c]` rather than `[:b:c]`, or I expect the wrong elements (R-609).

## 2. Passages that send a worker wrong, read two ways, or use a term the core does not give

1. **Lines 7, 49, 98 and 122: which differences between the paths are defects?** Confidence high.
   - Line 7 says that any difference between walk and the compiled path is a defect (P-180).
   - Three later passages state such differences as plain facts:
     - "Walk checks no static types, so it runs the code without the bound. The checker refuses it." (line 49)
     - "Walk converts a value other than a numeral by its run-time type; the checker chooses statically." (line 98)
     - "Walk runs it, except in a method that implements an abstract one." (line 122)
   - From the core, walk's type checking is off by decision until the switch-over (P-12).
   - So a worker can't tell which "walk accepts, the checker refuses" cases to record and which to leave alone. A literal reader would file a ledger row for each of these lines.
   - Fix: line 7 should exempt what walk does not check by P-12, or state that the defect is a difference in what a well-typed program does.

2. **Line 3: a P-N sentence "states a decision of the curator".** Confidence medium.
   - Many P-N sentences also report built behaviour, as "Both paths also refuse these (P-149)" (line 21).
   - A reader can't tell whether such behaviour is built, and so whether a path that does otherwise is a known state or a new defect.
   - Also, "A sentence without one states a fact of the tree" is too broad. Instructions ("Write `ZZ32` for `Int`") and comparisons with other languages ("Scala's linearization accepts it") carry no P-N and are not facts of the tree.

3. **Line 5: which source wins over `Specification/`?** Confidence medium.
   - The line says the papers win over the Working Draft and that the revival revises `Specification/` to follow them.
   - It doesn't say what to do where `Specification/` and `Papers/` still disagree: follow the papers by P-26, or explore it as a conflict, as the core's "When to explore" says.
   - "its examples that the revised specification... marks" can be read as the draft's examples or as `Specification/`'s own.

4. **Line 96 against the core's phase 4 and line 94: is a folded constant a numeral?** Confidence medium-high.
   - The core says that the fold turns an expression of numerals alone into "one exact value: a numeral, a quotient of two numerals or a boolean". So `2 + 3` becomes the numeral `5`.
   - Line 94 says that a folded constant "converts as a numeral does at a number type".
   - Line 96 says that a program's own type takes `2 + 3` only through a coercion from `ZZ32`: "a numeral coercion is not enough".
   - Either the fold's result is not a numeral, or a program's own type is not "a number type" in line 94's sense. The page says neither.
   - A worker who writes a `Byte` with only a numeral coercion will be surprised by `b: Byte = 2 + 3`. A worker who reads the core will expect the numeral coercion to apply.

5. **Line 96, last sentence: does `-3` fold?** Confidence medium.
   - "A negated numeral, as -3, is the type's prefix - on the coercion's result for 3."
   - If prefix `-` is one of the folded "arithmetic operators" (line 94), then `-3` is a folded constant. By the sentence before, it would then need a coercion from `ZZ32`.
   - For a library type, the page doesn't say whether `u: NN32 = -3` is a numeral out of range, refused statically (line 88), or `NN32`'s prefix `-` on 3, which raises at run time.

6. **Line 116 (R-1008): which path is right?** Confidence medium.
   - The line says that "the two paths sum in different types", but not which type is the rule. The pointer to `library.md` for the checker suggests the checker's.
   - It also gives no workaround. That the static argument or a typed local avoids the defect can only be inferred from "without a written static argument".

7. **Line 64 (P-48, P-51): does walk use the expected type?** Confidence medium.
   - The rule names no path, so by line 3 it holds on both. Its only pointer goes to the checker's gaps.
   - The core says that under walk an unfixed parameter takes its bound or stays open, and that "some other cases still get the empty type `Bottom`".
   - So a worker can't tell whether walk instantiating `mk()` at something other than `ZZ64` is a defect.

8. **Line 17 (P-152): why does `b` matter?** Confidence medium.
   - The example is valid only because `b: Box[\T\]` pins `T`. Without `b`, `x` alone could be a `P[\A\]` and a `Q[\B\]` at once.
   - "A value has at most one instantiation of a generic type, so ..." leaves this step out. A reader may conclude that `o[\T\](x: P[\T\])` beside `o[\T\](x: Q[\T\])` is valid too.

9. **Line 26: "An abstract functional method is such an overload".** Confidence low-medium.
   - This reads two ways: as "abstract ones count as well" or as "only abstract ones count".
   - The `h(self)` / `h(x: String)` example gives no fix. The fixes on lines 28-30 cover only the library's operators.

10. **Line 38: what "`override` widens" means.** Confidence medium.
    - The heading reads as "widens the parameter types" or as "widens its reach to every type below".
    - The page never says what overriding does to dispatch. Presumably the inherited, narrower declaration stops running for arguments of the overriding type.
    - "Declare it again without `override`" at the same parameter types sits next to line 21's "equivalent parameter types are duplicates". A reader can fear that the redeclaration is a duplicate.

11. **Line 40 (P-147) against line 24 (P-149).** Confidence low-medium.
    - Line 40 says that "Bodies ... together cover" an inherited abstract method.
    - Line 24 refuses an object whose body for that method is inherited from another trait.
    - The page doesn't say where the covering bodies must be declared.

12. **Line 49: what walk does with the `Index` bound.** Confidence low-medium.
    - "Write `I extends Index` ... in a generic of your own that runs under walk" is followed by "Walk ... runs the code without the bound". This reads as if the bound were optional under walk. The reason, that walk will check it after the switch-over, is missing.
    - "Walk checks no static types" also clashes with lines 7, 26 and 36, where walk checks declarations at load.

13. **Line 19: no alternative is given.** Confidence low.
    - The page doesn't say what to write instead of the refused top-level `opr +(a: V, b: V)`. Presumably it is a functional method in `V`.
    - It doesn't say whether a top-level function at exactly the functional method's types is allowed.
    - The citation `basic/components/source-code.tex` lacks its `Specification/` prefix.

14. **Line 58: string literals hide R-923 in a test.** Confidence medium.
    - "Two string literals of one text are one object (P-171)" has a consequence that is never stated. A test that builds `V("a")` twice, or a four-tuple from literals, compares `true` and hides both R-923 and the `V(s) = V(t)` trap.
    - A test writer needs: use computed strings.

15. **Line 84 (R-1064): an unmarked silent defect, filed under Numbers.** Confidence medium.
    - R-1064 gives "no message", but it is not marked "Silent defect", against the convention of line 9. A scan for that marker misses it.
    - The `typecase` advice sits under "Numbers", where a worker writing a `typecase` won't look for it.

16. **Line 68: "Three `where` forms are built".** Confidence low-medium.
    - Lines 77-78 (R-774, R-777) show that walk and the runtime don't fully build the first two forms. "Built" therefore needs a path.

17. **Line 118: what `BIG MAX` answers over an empty generator.** Confidence low.
    - The line says that `BIG MAX` "still answers `R`", but not what it does over an empty generator.

18. **Line 92: "a numeral type is valid only as the parameter type of a coercion or an operator".** Confidence low.
    - No example says which operator would take a numeral type.

19. **Line 11: which library the suites compile against.** Confidence low.
    - The page doesn't say whether the suites' compiled runs use `FORTRESS_LIBRARY=one` or the prelude. A worker who writes a compiled-path test needs to know which one the harness applies.

20. **Terms that the core does not give.** Confidence low.
    - "expected type" (lines 64, 116) is used without definition. Line 88's list of places is the nearest thing to one.
    - "meet" is used here and in the core without definition. Line 47's "intersection type" implies it.
    - A `comprises` clause "that lists only `...`" (line 44) is Fortress syntax that the core doesn't give.
    - `typecase` and "arm" (line 84) are not in the core.
    - "Exclusion" means the `excludes` relation on line 17, but the exclusion rule (two instantiations of one generic trait) on lines 5 and 36.
    - "Working Draft", "declared domain", "Meet Rule", `HasRank`, "conditional extension", "place", "numeral coercion", "promotion" and "low-bits function" are all defined where they are used, so they are not a problem.

## 3. Repair history, or detail that changes no action and prevents no misunderstanding

The page holds no repair history: it has no "was", "now fixed" or batch talk. Three passages fail both of Astra's questions, the first two only weakly:

- **Line 86: "Both lie below `Numeral`, a sibling of the number types."** Confidence low-medium. A worker never writes `Numeral`, and line 92 already says where a numeral type is valid. It would earn its place only if it said "a numeral is not a `Number`" as a consequence.
- **Line 94: "The string concatenation `||` of string literals folds too (P-171)."** Confidence low. It changes no arithmetic action. It matters only for the literal identity of line 58, so it belongs there, tied to the test trap in 2.14, or nowhere.
- **Line 47: "unlike `this` in Java's `Comparable<T>`".** Confidence low. "Needs no cast" already carries the action.

I considered and kept:
- the error-message strings on lines 19 and 82, which let a worker match an error to its rule;
- "Scala's linearization accepts it" (line 24);
- "Unlike Java's `permits`" (line 40);
- "Unlike in the Working Draft" (line 49).

Each of these prevents a likely misreading by a worker who knows Scala or Java, or who reads the team's draft.
