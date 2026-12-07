# Cold read of orientation.md (2026-12-06)

I read only `CLAUDE.md`, the core (`.claude/skills/fortress-repo/SKILL.md`) and `orientation.md`. I opened no other source. I took "Astra's two questions" as the brief states them: does the passage change an action, and does it prevent a misunderstanding. Line numbers are those of `orientation.md` unless marked "core".

## 1. What I would do differently, section by section

### Preamble (lines 1-9)
- Take a rule as holding on both paths unless it names one. Treat a sentence that cites P-N as a curator decision. Treat any other sentence as a fact of the tree, and do not cite it as a decision.
- When the spec and the papers conflict, the later one wins (P-26), so the papers win over the early spec text. Do not copy Working Draft (`Specification-1.0-frozen/`) examples that the revised text marks "Not allowed".
- Do not trust old notes, team tests or my training about behaviour: they describe the team's walk.
- When walk and the compiled path disagree, or either one breaks a rule here, treat it as a defect of that path (P-180), not as a rule. Record it or fix it as `tests-writing.md` says. A program that one path accepts is not shown to be valid.
- To check a "Numbers" rule on the compiled path, compile with `FORTRESS_LIBRARY=one`. The prelude lacks `QQ`, `Index`, `/` except at `RR64`, and some conversions and powers. Do not fix those gaps in the prelude.
- Limits: I cannot tell which spec text counts as "early", whether "old note" includes the record's notes, or how to find the ledger row for a divergence that the text gives without an R-number (see 2.3-2.7).

### Dispatch and overloading (lines 11-24)
- I may overload on static-parameter bounds alone. The overloading rules apply to declared domains. The most specific declaration runs, whatever the order in which the declarations are written.
- Do not declare two functional methods with equivalent parameter types, wherever `self` stands. Do not declare a method in one trait both abstract and with a body at the same parameter types. When an object inherits an abstract functional method from one trait and its body from another, it must declare the method itself.
- An abstract functional method counts in the Meet Rule. When my trait declares its own functional `+`, `-`, `MIN` or `MAX`, I must do one of three things: declare it `excludes { Number }`; if it extends `Number`, declare it `excludes { HasRank }`; or declare the operator in an object.
- Limits: I do not know whether the checker refuses too (only walk is named), whether other array-and-number operators (`*`, juxtaposition) cause the same overlap, or what `HasRank` is.

### Traits and objects (lines 26-48)
- Check the exclusion rule with the compiled checker, because walk runs a type that breaks it (R-416).
- Write `override` only when my parameter types are strictly wider than the inherited ones. To replace a declaration at the same parameter types, declare it again without `override`. The overriding return type must be a subtype. Never write a Java-style `override` in the library: under walk it stops every program.
- In a self-typed trait, use `self` as `T[\X\]` met with `X`, with no cast.
- Bound index parameters `I extends Index`. Index with `ZZ32`, the only integer type that extends `Index`, so convert a `ZZ64` first. `m[i, j]` passes one tuple index.
- Give a value object with string or reference fields its own `=`, or compare its parts. Compare tuples of four or more elements element by element (R-923). Write `≣` for strict equivalence, not `≡`, which is `EQV` on booleans only. In a test, compute the strings that I compare: two literals of one text are one object and hide the defect.
- Limits: I cannot tell whether the self-type and `Index` divergences (the checker refuses, walk does not) have ledger rows. "An override in a trait reaches every type below it" gives me no action.

### Static parameters, `where` clauses and sizes (lines 50-58)
- Use only the three `where` forms that are built. Do not rely on conditional extension at run time, because walk and the runtime apply it at every instance (R-774). The checker treats any other `where` clause on an `extends` as unconditional. Walk does not check a method's condition on a dotted call (R-777).
- Limits: the core (line 133) sends me here for the cases where walk still instantiates at `Bottom`, and the heading promises sizes. Neither is here. Nor is the form of "a `where`-clause variable in a `comprises` clause".

### Numbers (lines 60-90)
- Write `ZZ32`, `ZZ64`, `RR64`, `ZZ` and `NN64`, never the team's `Int`, `Long`, `Float`, `BigNum` or `UnsignedLong`. "Float is undefined" means exactly that. Write a catch-all `typecase` arm as `x: Any =>`, and check the type names in tuple arms (R-1064).
- Declare my own number type below `Number`, never extending a number type. It takes numerals only through a numeral coercion generic over `nat n, nat r, nat v`. A coercion from `ZZ32` never takes a numeral.
- To get exact values, type the binding: `q: QQ = 0.1` is `1/10`, but after `x = 0.1`, `x` stays `RR64`. An untyped large numeral defaults to `ZZ64` or `ZZ`.
- A test of run-time arithmetic needs a variable operand, because an expression of numerals alone folds exactly.
- Write lossy conversions out, as `x.asRR64` for a `ZZ64`. Expect "Ambiguous coercion" where several declarations apply only by coercion.
- A numeral picks a more specific overload that its coercion reaches (`k(5)` runs `k(x: NN32)`), except beside a generic overload (R-1017).
- Use the `as*` getters for checked integer conversions. Use `narrow`, `widen`, `signed`, `unsigned` and `big` for low bits. For a `ZZ`, write `z.asZZ32`.
- Over `T extends Number`, nothing can be called: write the function once for each number type. Convert before comparing numbers of different types, because `ZZ64 = RR64` gives `false` with no error.
- An integer base at a negative exponent raises; write `2.0^(-1)` or `(2/3)^(-1)`. `/` on two integers gives a `QQ`. Use `DIV` to truncate, and make one operand a float for float division.
- Limits: I do not know whether an out-of-range numeral (`k(-5)` beside `k(x: NN32)`) falls back to another overload or is refused. I do not know the call form of the low-bits functions, which path R-1017 is on, or what promotion gives when no narrowest type exists (`ZZ64` with `RR64`).

### Reductions and comprehensions (lines 92-96)
- When a reduction's value goes to a field, a method's return, a top-level variable or an assignment, walk sums at the join of the element types, not at the declared type (R-1008). Test such code on both paths.
- For a reduction of my own with no identity, extend `AssociativeReduction[\R\]` and declare `simpleJoin` at `R`, never at `Any` or untyped. Do not copy the team's tests.
- Limits: the text gives no syntax for a written static argument of a clause form. It does not say what `BIG MIN` does on an empty generator, or what `BIG //` is.

### Implementation limits (lines 98-102)
- Write every parameter type (R-405).
- Under walk, write the left bound of a strided subscript explicitly (R-609).
- Limit: I cannot tell whether R-609 concerns only an omitted left bound.

## 2. Passages that send a worker wrong, read two ways, or use a term the core does not give

1. **Missing target of the core's pointer (line 50). Confidence high.** The core (line 133) says "Some other cases still get the empty type `Bottom` under walk (`references/revival-changes.md`, "Static parameters")". The section of that name holds no `Bottom` content. Its heading promises "sizes" and holds none. A worker who follows the core finds nothing, and cannot tell whether those cases are gone or the text was dropped.
2. **Line 13, the headline "Overloads may differ only in their static parameters (P-45)." Confidence high.** It reads as a restriction ("must differ only in"), the opposite of the permission meant ("may differ even if only in"). The example rescues a careful reader. A worker who skims the bold headlines gets it backwards. Suggested wording: "Two overloads may differ in nothing but their static parameters".
3. **Line 7, "the path has a defect with a ledger row". Confidence medium-high.** It reads either as "a row exists" or as "the defect deserves a row". On the first reading, a worker skips recording the defect. On the second, a worker may file a duplicate.
4. **Path divergences without a label or an R-number. Confidence medium-high.** The preamble says that a divergence is a defect with a row, and that a "Silent defect" line marks one that gives no error. These divergences give no error, yet carry neither the label nor an R-number:
   - line 37: the checker refuses a `T[\A\]` that is not an `A`; walk does not;
   - line 39: walk runs an indexed type without its `Index` bound; the checker refuses it;
   - line 58: the first of the "Silent defects" (the checker reads other `where` clauses as unconditional) has no R;
   - line 76: walk converts by run-time type, the checker statically;
   - line 96: walk refuses `simpleJoin` at `Any`, and the checker is not mentioned.
   The core says to look up the ledger before investigating. Here the worker has no ID, and cannot tell a known defect from a gap to explore.
5. **Line 3, sentence-level citation. Confidence medium.** "A sentence without [a P-N] states a fact." Most paragraphs cite their P-N only in the bold headline. By the letter, the sentences after it are facts; by the paragraph, they are decisions. Line 13's "The more specific declaration's return type must fit at every instance" is one example. The difference matters for citing, and for the core's test of "new evidence against a decision". The core's citation rule (core line 164) also allows only a brief, the record or a primary source. The skill is none of these, so a fact stated here cannot be cited without opening its source.
6. **Line 5, "the type papers win over the early text of the specification". Confidence medium.** "Early text" means either the Working Draft (named in the next sentence) or the earlier-written parts of `Specification/`. On the first reading, a conflict between `Specification/` and `Papers/` is still a conflict to explore (core, "When to explore"). On the second, P-26 settles it.
7. **Line 5, "An old note ... can be right about the team's walk and wrong here". Confidence medium.** "Old note" may include the notes of the record under `explorations/`, which the core tells a building worker to take as given. The passage does not say which source to trust.
8. **Line 7, "Where walk and the compiled path differ ... the path has a defect". Confidence low-medium.** When the paths differ on something that no rule here covers, "the path" does not say which one is defective. The answer is presumably to explore, but the text does not say so.
9. **Line 20, the Meet Rule remedies. Confidence medium.** "Do one of these, or walk refuses the program at load" names only walk, although line 3 makes both paths the default. The list "`+`, `-`, `MIN` or `MAX`" reads as exhaustive. `HasRank` is a term the core does not give (low risk: it reads as "arrays").
10. **Line 20, "An abstract functional method counts". Confidence low.** It can mean that it counts as an overload that needs a cover, or that it counts as the cover. The example settles it: the first.
11. **Line 30, `override`. Confidence medium-low.** In "overrides ... only where the inherited parameter types are strictly narrower", "where" means either "in the case that" or "on the argument types where". "An override in a trait reaches every type below it" states no rule that I can act on.
12. **Line 35, "or by a self-typed trait that `T` extends". Confidence low-medium.** It does not say at which instance: bounded by `S[\X\]`, or by any `S[\...\]`?
13. **Line 39, "in a generic of your own that runs under walk or is checked against the one library". Confidence low.** The case left out, a compile against the prelude (which lacks `Index`, line 9), is left for the reader to infer.
14. **Lines 41-48, the glyphs `≣` (`SEQV`) and `≡` (`EQV`) differ by one stroke. Confidence low.** Nothing warns that typing `≡` for strict equivalence gives `EQV`, which takes booleans only.
15. **Line 64, the type mapping and its placement. Confidence low.** "Write `ZZ32`, `ZZ64`, `RR64`, `ZZ` and `NN64`" maps by position, without "respectively". `Float`→`RR64`, not `RR32`, is the one a worker could guess wrong. The `typecase` rule and R-1064 sit under "Numbers", where a worker looking for `typecase` would not search.
16. **Line 72, "The static arguments are naturals of any size, each converting where it stands". Confidence medium.** The core (line 133) sends the reader here for "a numeral coercion's static parameters follow their own rule". This sentence is that rule, but it says so only through line 66's phrase. It should say outright that, used as values, `n`, `r` and `v` convert as numerals do, not as `ZZ32` (the core's general rule).
17. **Line 76, "The exception is one that takes the call's numerals at their default". Confidence low-medium.** It is terse. "One" is the declaration that is then chosen instead of stopping with "Ambiguous coercion", and the reader must work that out.
18. **Line 78, "Silent defect (R-1017)" names no path. Confidence low.** By line 3 it holds on both paths, yet the neighbouring silent defects name walk.
19. **Lines 80-84, the low-bits functions. Confidence low.** The call form is not given: `narrow(x)` or `x.narrow`? "is the only one on `ZZ`" means the only low-bits function on `ZZ`.
20. **Line 86, "Each number type converts into `RR64` by `x.asRR64`". Confidence low.** It comes right after "Generic code over `T extends Number` can call no method", so it can be read as making `asRR64` available on such a `T`.
21. **Line 94, R-1008. Confidence medium.** It says what differs but not what to do. "Without a written static argument" implies writing one, but the form is not given. `RR64` sums are the microGPT case.
22. **Line 96, "`BIG //`". Confidence low.** The core does not give this term.
23. **The term R-N. Confidence medium that it is undefined; low risk.** Neither the core nor the orientation says that R-N is a gap-ledger row. The reader has to infer it.
24. **The fold in core line 71 against line 74. Confidence low.** Core phase 4 says the fold yields "a numeral, a quotient of two numerals or a boolean". Line 74 adds `||` of string literals. The core understates the fold.
25. **Line 62, "Declare a program's own number type below `Number` (P-160)". Confidence low.** It does not point back to line 23: such a type with its own `+` also needs `excludes { HasRank }`.
26. **Line 13, "The overloading rules of `SKILL.md`". Confidence low.** This works while the file stays a reference file. If it is merged into `SKILL.md`, it refers to itself.

## 3. Repair history, and detail that changes no action and prevents no misunderstanding

I found no repair history: no batch numbers, dates, "was fixed", or earlier states of the tree. The passages that fail both questions:

- **Line 100, "Walk runs it, except in a method that implements an abstract one."** The headline already says to write every parameter type. Which cases walk accepts changes nothing.
- **Line 96, the headline "lifts its elements to `Maybe[\R\]` inside the reduction".** This is mechanism. The action is "declare `simpleJoin` at `R`". Keep the action and drop the lift, or move it below.
- **Line 62, "`QQ` is a trait whose values are the value object `Ratio` (P-166)."** Nothing in the file acts on it. It is borderline: it would matter only for a `typecase` on `QQ`, which the file does not mention.
- **Line 66, "No numeral value exists at run time, so a numeral type has no getters and no `=`."** Line 70 (a receiver takes the default) and line 86 (`u = 0` through the coercion) already give the behaviour that a worker meets. It is borderline.
- **Line 74, the list of operators that the fold leaves alone.** The action is the last sentence, "needs a variable operand". The list matters only for reading the result of a probe. It is borderline: keep it if it is short.
- **Line 62 "flat siblings (P-43)" and line 13 "The more specific declaration's return type must fit...".** These repeat the core (lines 130 and 134), adding only the P-citation and "at every instance".
