# Cold read 2 of the orientation (orientation-2026-12-06/orientation.md)

Read: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md` (the core), and `orientation.md`. Nothing else was opened. Line numbers are those of `orientation.md` unless they say "core".

## 1. What I would do differently, section by section

### Preamble (lines 1-11)

- A sentence that cites a P-N is a curator decision: I carry it out and cite it as a decision. A sentence with no cite is a fact of the current tree: I build on it but do not call it a decision.
- A rule holds on walk and on the compiled path unless it names one of them.
- When the Working Draft (`Specification-1.0-frozen/`) and the type papers disagree, I follow the papers (P-26). I copy no Working Draft example that the revised text marks "Not allowed" (P-97). Team notes, team tests and my own training can be wrong here.
- If the paths differ, or one of them departs from a rule here, that path has a defect (P-180). I record it or fix it as `tests-writing.md` says. If no rule decides the case, I explore. A program that one path accepts is not proven valid, and walk's load check also refuses some valid programs. Before I change code just to get past walk, I look the case up in `interpreter.md`, "What walk checks".
- R-N is a ledger row (a defect, or a case no rule decides yet). An F-N cited instead of a row is also a known defect. "Silent defect" means the defect gives no error and I could easily meet it.
- The rules are for the one library. To test a rule on the compiled path I compile with `FORTRESS_LIBRARY=one`. Without it, the compiler's prelude lacks `QQ`, `Index`, integer `/` and some conversions and powers. I never fix those gaps in the prelude.
- Limit I cannot state: how `Specification/` ranks against `Papers/`, and whether P-26 settles anything other than papers against the Working Draft (see 2.F).

### Dispatch and overloading (lines 13-28)

- I may write overloads that differ only in the bounds of their static parameters (P-45). I judge exclusion, specificity and the meet on declared domains: the argument types a declaration accepts at some instance within its bounds. The more specific declaration's return type must fit at every instance. The most specific declaration runs, whatever order they are written in.
- I never declare two functional methods with equivalent parameter types, even with `self` in different positions. I never declare one method both abstract and with a body at the same parameter types in one trait. If an object inherits an abstract method from one trait and its body from another, I declare the method in the object (P-149).
- If a trait of mine declares its own functional `+`, `-`, `MIN` or `MAX`, I do one of three things: declare it `excludes { Number }`; if it extends `Number`, declare it `excludes { HasRank }`; or move the operator into an object (P-160). Otherwise walk refuses the program at load with "fails the Meet Rule". The checker does not catch this clash with the library (R-918), so I check it by running under walk.

### Traits and objects (lines 30-52)

- Only the checker enforces the exclusion rule, so I compile to check it. Walk runs a type that breaks it (R-416).
- I write `override` only when I replace inherited declarations whose parameter types are strictly narrower than mine. To replace one at the same parameter types, I redeclare it without `override`. The overriding return type must be a subtype. An `override` that overrides nothing is refused, and in the library it stops every program under walk.
- In a self-typed trait (P-146), `self` is `T[\X\]` met with `X`, so I need no cast. A type that extends `T[\A\]` must be an `A`. The checker enforces this and walk does not (R-893).
- I bound every index parameter with `I extends Index` (P-156). Only `ZZ32` of the integer types is an `Index`. A tuple of indices is one `Index`, so `m[i, j]` passes one argument. Walk will not catch a missing bound; the checker will.
- Where a type declares no `=`, `=` is `SEQV` (P-168). Values of different types are never equal. Value objects compare field by field, floats by their bits, reference objects (strings among them) by identity, and functions possibly unequal. Two literals of the same text are one object (P-171). `≡` and `≢` are for booleans only. So I give my value objects an `=`, or compare their parts. I do not trust `=` on a tuple of four or more elements that holds strings (R-923).

### Static parameters, `where` clauses and sizes (lines 54-66)

- I use only the three built `where` forms (P-151):
  - conditional extension under trait constraints alone;
  - a function's or method's condition on its own static parameters;
  - a `where`-clause variable in `comprises`.
- I do not count on a conditional extension to steer dispatch at run time, because both runtimes apply it at every instance (R-774). An `extends` under any other kind of `where` is read as unconditional (F-255). Walk lets through a dotted call that breaks a method's condition (R-777), so I compile to check that.
- The section has nothing on sizes and nothing on static-parameter instantiation (see 2.A).

### Numbers (lines 68-100)

- The types:
  - `ZZ32`, `ZZ64`, `ZZ`, `NN32`, `NN64`, `RR32` and `RR64` are value objects. `QQ` is a trait whose values are `Ratio` objects.
  - My own number type goes under `Number`. Nothing can extend the seven.
  - `Int`, `Long`, `Float`, `BigNum` and `UnsignedLong` do not exist. I translate them.
  - A `typecase` catch-all is written `x: Any =>`. Under walk, a tuple arm with an undefined type name matches anything (R-1064).
- Numerals:
  - Exponent notation does not parse.
  - At a typed place whose type has a coercion from the numeral type, the numeral converts exactly into the integer types and `QQ`, and with one rounding into the floats. It is refused if out of range, or if it rounds to an infinity.
  - Anywhere else a numeral takes its default (`ZZ32`, then `ZZ64`, then `ZZ`; `RR64` with a radix point), and the value keeps that type.
  - My own type takes a numeral only through a numeral coercion, generic over `[\nat n, nat r, nat v\]` and optionally bounded by a `where`. It takes a folded constant only through a coercion from that constant's default type. Coercions do not chain. `-3` is the prefix `-` applied to the coercion of `3`.
- Constant folding:
  - Expressions of numerals alone fold exactly before the checker. A test of run-time arithmetic therefore needs a variable operand. Both `2147483647 + 1 = 2147483648` (a `ZZ64`) and `0.1 + 0.2 = 0.3` hold.
  - Wrapping, saturating, bitwise and shift operators are not folded. Neither are division by zero, an integer base with a negative exponent, or a result that can be `-0.0`.
- Conversions and overloads:
  - Implicit conversions are exact only. Lossy ones are written out, e.g. `.asRR64`.
  - A generic call promotes its arguments to the narrowest common coercion target. When the candidates tie, it fails with "Ambiguous coercion", unless one of them takes the call's numerals at their default type.
  - A numeral can choose a more specific overload that its coercion reaches (`k(5)` picks `NN32` over `Any`), but not a sibling (`f(1.5)` picks `RR64`, not `RR32`). Where a generic overload sits beside `NN32`, the generic wrongly runs (R-1017).
  - Integer conversions: the `.asX` getters are checked and raise `IntegerOverflow`. `narrow`, `widen`, `signed`, `unsigned` and `big` keep the low bits. For a `ZZ`, I write `.asZZ32`.
- Generic code and operators:
  - `Number` declares nothing, so I write one function per number type rather than generic arithmetic over `Number`. Numbers of different types are `=` only through a coercion. A `ZZ64` compared with an `RR64` is silently `false`.
  - An integer `^` keeps its base's type. A negative exponent raises for every base but `1` and `-1`.
  - `/` on two integers gives a `QQ`. For truncation I use `DIV`. For a float result, one operand must be a float, and a `ZZ64` goes through `asRR64`.

### Reductions and comprehensions (lines 102-106)

- For `SUM`, `PROD`, `BIG MAX` and `BIG MIN` with no written static argument, the two paths can pick different element types. Walk looks only at the declared type of a local variable or of a top-level or local function's return. The checker uses the expected type of the place, so methods, fields, top-level variables and assignments diverge (R-1008). I would bind the result to a typed local, or write the static argument.
- In a reduction without an identity, I declare `simpleJoin` at `R`, never at `Any` or without a type. I do not copy the team's tests.

### Implementation limits (lines 108-112)

- I write every parameter type. There is no inference (R-405), and the checker refuses a missing type unless the exported api declares it.
- In a strided subscript I write the lower bound explicitly, because walk counts `[:b:c]` from the wrong end (R-609).

## 2. Passages that send a worker wrong, read two ways, or use a term the core does not give

**A. The core points to content this file does not hold. Confidence: high.**
- Core line 133 sends the reader to `revival-changes.md`, "Static parameters", for "some other cases [that] still get the empty type `Bottom` under walk".
- The section that should hold them (lines 54-66) covers only `where` forms. It never mentions `Bottom` or instantiation.
- Its heading also promises "sizes", and nothing on sizes follows.
- A worker who follows the core's pointer finds nothing there.
- Fix: add the `Bottom` cases with their row and drop "sizes" from the heading, or change the core's pointer.

**B. Is walk accepting an ill-typed program a defect or not? Confidence: medium-high.**
- Line 3 says "A rule holds on both paths unless it names one". Line 7 says that where the paths differ, "the path has a defect" (P-180).
- Core line 76 says walk has no static types and runs ill-typed programs by design.
- The file labels some cases where walk accepts and the checker refuses as defects: R-416 (line 32), R-893 (line 41) and R-777 (line 66).
- It states others as plain facts, with no row and no label:
  - line 43: "Walk runs the code without the bound; the checker refuses it";
  - line 86: "Walk converts a value other than a numeral by its run-time type; the checker chooses statically". This one gives no consequence: can the two choices differ?
  - line 106: walk's refusal of `simpleJoin` at `Any`, with nothing said about the compiled path.
- On a new case like these, a worker cannot tell whether to record a defect (P-180) or treat it as walk's expected behaviour (core line 76). "The path has a defect" also does not say which of two differing paths has it.
- Fix:
  - say in line 7 whether a static type error that walk misses counts as a defect;
  - mark each one-path sentence as one of three things: a rule, a defect with its row, or expected behaviour.

**C. A P-N cite does not always mean a decision. Confidence: medium.**
- Line 3 says a sentence that cites a P-N states a decision.
- Line 32, "Only the compiled checker refuses a type that extends two instantiations of one generic trait (P-43, P-97)", cites two P-Ns but describes a defect of walk. Read literally, it turns that defect into a decision.
- Line 70, "Declare a program's own number type below `Number` (P-160)", cites P-160, which line 22 uses for the Meet Rule. A cold reader cannot tell whether one of the two cites is wrong.

**D. What to cite for a sentence with no P-N. Confidence: medium.**
- Line 3 says "build on it, but do not cite it as a decision".
- Core line 164 allows only three sources: the brief, a record entry, or a primary source. A sentence in a skill part is none of these.
- A worker writing a claim from such a sentence does not know whether to cite the skill or reproduce the behaviour first (core line 165).
- Fix: say which.

**E. P-26's scope, and an undefined term. Confidence: medium.**
- Line 5: "The team's later decision wins over its earlier one (P-26), so the type papers (`Papers/`) win over the Working Draft." This reads two ways:
  - as a general rule to settle any conflict between team sources by date, which sidesteps the core's "explore a conflict" (core line 155) and needs dates the worker does not have;
  - or as covering only papers against the Working Draft.
- "The revised text" is a term the core does not give. Presumably it is `Specification/`, but nothing says which wins between it and `Papers/`.

**F. "No rule here" means this part, or the whole record? Confidence: medium.**
- Line 7: "If no rule here decides the case, explore it."
- The core's trigger (line 163) is "the record does not settle". Read as "this part only", the line sends a worker to explore a case that POSITIONS, FACTS or another part already settles.
- Fix: "if neither this part nor the record decides it".

**G. "Test it as one with a row" is undefined. Confidence: medium.**
- Line 9: "test it as one with a row".
- The core names no procedure for testing a defect that has a row. Presumably it means an `XXX` expected-failure test that cites the entry.
- Fix: say that.

**H. The type of a folded non-integer result is unclear. Confidence: medium.**
- Line 82: "Any other result is one exact constant that converts as a numeral does at a number type, or takes its default. A quotient that is not whole stays `n / d` and defaults to `QQ`."
- Take `y = 0.1 + 0.2`. It folds to exactly 3/10. Is its default `RR64`, because its operands had a radix point, or `QQ`, because the result is a non-whole quotient?
- This decides whether later `RR64` arithmetic on `y` typechecks. Line 78 says the default sticks.
- "Number type" here means the library's types. Line 84 shows that a program's own number type is treated differently.

**I. The term "clause form" is defined and then not used. Confidence: medium.**
- Line 104: "A clause form is a reduction or comprehension with generators in brackets".
- The next sentence never uses the term. So the reader cannot tell whether R-1008 covers only bracketed generators, or also `SUM a` over a collection.
- No remedy is stated either. Is writing the static argument the fix, and how is it written?

**J. Undefined `where` and `comprises` terms. Confidence: medium.**
- These terms do not come from the core:
  - line 60, "a `where`-clause variable in a `comprises` clause";
  - line 58, "trait constraints";
  - line 38, "a `comprises` clause ... that lists only `...`".
- Line 80, "A `where` clause on the coercion bounds the numerals", puts a numeric bound on `v`. It does not say which of P-151's three built forms that is, so it reads like a fourth form.

**K. "A generic one fails at its first join". Confidence: medium-low.**
- Line 106. Does this mean any generic reduction, or a generic one that declares `simpleJoin` at `Any` or without a type?
- What `BIG MAX` answers over an empty generator is not given. The `Maybe` lift suggests something happens, but "still answers `R`" leaves it open.

**L. "Silent defect" does not fit R-1008, and "Not settled" is undefined. Confidence: medium-low.**
- Line 9 defines "Silent defect" as a defect that "gives no error".
- R-1008 (line 104) is labelled silent, yet its example "raises `IntegerOverflow` under walk".
- The opener "Not settled" (line 72) is never defined in line 9. Line 72 also gives no compiled-path behaviour for R-1064.

**M. The limit on writing the `Index` bound is oblique. Confidence: low-medium.**
- Line 43 says to write `I extends Index` "in a generic of your own that runs under walk or is checked against the one library". That sounds like a narrowing, yet almost every generic runs under walk.
- The real exception is code checked against the prelude, which has no `Index`. A reader can only work that out by combining this line with line 11.

**N. Low-confidence points.**
- Line 11 lists `Index` among what the prelude lacks "of 'Numbers'", but `Index` is in "Traits and objects".
- Line 34 says "under walk a Java-style `override` in the library stops every program", although line 34 also says both paths refuse it. Why only walk?
- Line 15: the relation between `Shape` and `Round` is not given, so the example works only if the reader assumes `Round` extends `Shape`.
- Line 88: "strict subtypes" leaves out "of the declaration that fits the default type".
- Line 82: a Java reader takes `||` as boolean or. The file never says that it concatenates strings.
- "Nest" (line 22), "meet" (line 22) and "receiver" (line 78) are not in the core. All three can be inferred.

## 3. Repair history, or detail that changes no action and prevents no misunderstanding

- No passage tells repair history (what was fixed, when, or how the revival used to behave).
- Line 106, first sentence ("lifts its elements to `Maybe[\R\]` inside the reduction"), with "`BIG MAX` over a generator still answers `R`": this is internal mechanism. The only action in the paragraph is "declare `simpleJoin` at `R`". The second sentence exists only to undo a misreading that the first one invites. Cut both, unless they explain the empty-generator result. Confidence: medium.
- Line 54, the words "and sizes" in the heading: there is no content behind them. Confidence: high.
- Line 15, "which the Working Draft refuses": this is team-draft history. Line 5 already says the Working Draft loses. Confidence: low.
- Line 74, the meaning of `n`, `m`, `r`, `v` and the `3.125` example: only a worker writing a numeral coercion needs this. It belongs beside line 80, or in `library.md`. Confidence: low.
- Line 96, "At a known number type, `x.asRR64` converts into `RR64`": this repeats lines 86 and 100. Confidence: low.
