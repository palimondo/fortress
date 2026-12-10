# Cold read of the orientation (climb-batch-39d)

Read: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md` (the core), and `explorations/compile-ladder/climb-batch-39d/orientation/orientation.md`. Nothing else was opened. Line numbers below are the orientation's.

The file's first sentence and its heading "Numbers" match what the core says of `references/revival-changes.md` (core lines 4, 71, 133, 195, 204). The core never says "orientation". If the file is renamed, the core's six pointers to `revival-changes.md` need changing, and the heading "Numbers" must stay.

## 1. What I would do differently, section by section

### Preamble (lines 3-11)

- I would treat a sentence that names P-N as a curator decision. I would treat a sentence without one as a fact of the tree, and cite it by code or a test, never by P-N.
- Where the type papers and the Working Draft (`Specification-1.0-frozen/`) disagree, I would follow the papers. I would treat `Specification/` as a revision that follows the papers. I would not copy any example that `Specification/` marks "Not allowed".
- I would not trust an old team note, a team test or my own memory of Fortress when it conflicts with this file.
- When the two paths disagree, I would record or fix the difference as a defect, as `tests-writing.md`, "How a defect is recorded", says. I would not take either path's behaviour as the rule.
- I would not take a program's acceptance by one path as proof that it is valid. Before I change a program or walk because walk refused it, I would look the case up in `interpreter.md`, "What walk checks".
- For a defect cited by F-N, I would write the test as for a ledger row and cite the F entry.
- I would read "no error" on a path as weak evidence wherever a passage says "Silent defect".
- I would compile with `FORTRESS_LIBRARY=one` to check against these rules. I would expect a default compile, which uses the prelude, to lack `QQ`, `Index`, `=` over `Any` and integer `/`. I would not fix the prelude.
- Limits:
  - The file does not say which path to fix when the two differ.
  - It does not say whether P-26 settles conflicts other than papers against the Working Draft (see 2.D).

### Dispatch and overloading (lines 13-32)

- I may overload on static-parameter bounds alone. I would check the Return Type Rule at every instantiation, not at one.
- I would not order overloads as match cases. The most specific declaration runs, whatever the order.
- I would make generic overloads disjoint by excluding over the whole tuple of parameter types. Two instantiations of one generic type count as disjoint.
- I would never declare a top-level function more specific than a functional method of the same name, even in the same component. Walk will not catch it unless both the function and the trait are generic (R-1385).
- I would not declare two functional methods whose parameter types are equivalent with `self` in different positions.
- I would not declare one method both abstract and with a body at the same types.
- In an object that inherits an abstract functional method from one trait and its body from another, I would redeclare the method.
- A trait of mine that declares its own functional `+`, `-`, `MIN` or `MAX` needs one of three fixes, or walk refuses it at load with "fails the Meet Rule":
  - `excludes { Number }`;
  - if the trait extends `Number`, `excludes { HasRank }`;
  - the operator declared in an object.

  The checker will not warn me against the library's operators (R-918).
- Limits: only those four operators are named. Nothing is said of `*`, juxtaposition or `/` between arrays and numbers.

### Traits and objects (lines 34-60)

- I would not rely on walk to refuse a type that extends two instantiations of one generic trait (R-416).
- I would use `override` only to widen: the inherited parameter types must be strictly narrower than mine. To replace a method at the same types, I would redeclare it without `override`. A Java-style `override` is refused on both paths, and under walk one in the library stops every program. The overriding return type must be a subtype.
- I would not expect `comprises` to list every direct subtype.
- I would implement an inherited abstract method with several narrower bodies only where together they cover its parameter types.
- In a self-typed trait, I would use `self` as `T[\X\]` met with `X`, without a cast. I would make every type that extends `T[\A\]` an `A`. Walk does not check this (R-893).
- I would bound every index parameter by `Index`. I would index only with `ZZ32` among the integer types: `ZZ64` is not an `Index`. I would write `m[i, j]` as one tuple index.
- I would give every value object that holds strings or reference objects its own `=`, or compare its parts. The default `=` is `SEQV`: field by field, and identity for reference objects, strings included. Literal strings of one text are one object, so a test with literals can pass where computed strings fail.
- I would not use `≡` on non-booleans.
- I would not compare a tuple of four or more elements that holds strings with `=` (R-923).
- I would order pairs, triples and lists only where their element types are ordered.

### Static parameters, `where` clauses and sizes (lines 62-78)

- I would expect a generic call in argument position, such as `takesBox64(mk())`, to be instantiated from the callee's parameter type, one overload at a time. This applies only when no declaration fits the call as written.
- I would write symbolic size products in one order everywhere. `s0 s1` is not `s1 s0`, though numeral sizes fold.
- I would use only the three `where` forms:
  - conditional `extends` with unbinding `T extends Trait` constraints;
  - conditions on a declaration's own static parameters, or on its trait's;
  - a `where` variable in `comprises`.

  Under any other form, the checker reads `extends` as unconditional (F-255).
- I would not rely at run time on a conditional parent holding only where its condition holds (R-774).
- I would not rely on walk to refuse a dotted call that breaks a method's condition (R-777, R-1313).
- Limits: the file does not say whether walk performs the expected-type instantiation (see 2.P).

### Numbers (lines 80-112)

Types:

- I would write `ZZ32`, `ZZ64`, `RR64`, `ZZ` and `NN64`, never `Int`, `Long`, `Float`, `BigNum` or `UnsignedLong`.
- I would write a catch-all `typecase` arm as `x: Any =>`.
- I would never extend a library number type. I would declare my own type below `Number`.

Numerals:

- I would write no exponent numerals: `1.0E-9` does not parse.
- I would rely on a numeral converting exactly at a typed place: a typed binding, an assignment, a field, a parameter or a declared return type. I would rely on it taking its default elsewhere: `ZZ32`, widening to `ZZ64` or `ZZ`, and `RR64` with a radix point.
- I would remember that an untyped binding fixes the default type for good: `x = 0.1` makes `x` an `RR64`, and `q: QQ = x` is then refused.

My own number type:

- It needs a numeral coercion generic over `NaturalNumeral[\n, r, v\]`.
- It needs a coercion from `ZZ32` for folded integer constants, and one from `QQ` for folded fractions.
- It needs a prefix `-` for negative literals.
- A coercion from `ZZ32` alone never takes a numeral.

Arithmetic:

- In every test of run-time arithmetic, I would put a variable operand. An expression of numerals alone folds exactly and never overflows.
- I would expect integer `/` to give a `QQ`. I would truncate with `DIV`.
- I would get a float by `(1.0 s) / n` for `ZZ32` values, and by `asRR64` on each `ZZ64` operand.
- I would convert integers with `asZZ32` and its siblings, which are checked and raise `IntegerOverflow`. Where I want the low bits, I would use `narrow`, `widen`, `signed`, `unsigned` or `big`. From a `ZZ`, only `z.asZZ32`.
- I would write no generic arithmetic over `T extends Number`. I would write one function for each number type.
- I would convert explicitly before comparing numbers of different types. `ZZ64` against `RR64` is silently `false`.
- I would never raise an integer base to a negative exponent: `10^(-k)` raises. I would use `2.0^(-1)` or `(2/3)^(-1)`.

Overloads:

- I would expect `k(5)` to pick `k(x: NN32)` over `k(x: Any)`.
- I would expect `g(5)` to wrongly pick `g[\T\](x: T)` over `g(x: NN32)` (R-1017).
- I would expect "Ambiguous coercion" where several declarations apply only by coercion. The exception is a declaration that takes the numerals at their default type.

Limits:

- Promotion of a `ZZ64` with an `RR64`, which have no exact common type, is not covered.
- Whether `-3` folds for a program's own type is unclear (see 2.S).

### Reductions and comprehensions (lines 114-118)

- Where a `SUM`, `PROD`, `BIG MAX` or `BIG MIN` without a static argument feeds one of the places below, I would expect walk and the checker to choose different element types (R-1008):
  - a method's return;
  - a field;
  - an assignment;
  - a top-level variable.

  I would bind it to a typed local, or write the static argument.
- For my own reduction without an identity, I would declare `simpleJoin` at `R`, never at `Any`. I would not copy the team's reduction tests.
- Limits:
  - The file does not say which path is right in R-1008, nor how to write the static argument.
  - It does not say what `BIG MAX` answers on an empty generator.
  - Nothing is said of comprehensions, despite the heading.

### Implementation limits (lines 120-124)

- I would write every parameter type. A function without a return type takes it from its single api declaration, else from its body.
- Under walk, I would write the lower bound of a strided subscript, `[0:3:2]`, not `[:3:2]` (R-609). This remedy is my inference. The file states only the defect.

## 2. Passages that would send a worker wrong, read two ways, or use a term the core does not give

A. **Sentence scope of P-N (line 3). Medium.** The rule works sentence by sentence. Most paragraphs open with a bold sentence that names P-N, followed by sentences that read as the content of that decision:

- the return-type condition under P-45 (line 15);
- the definition bullets under P-146 (lines 42-45);
- the fold's limits under P-173 (line 94).

By the rule, each of those is a "fact of the tree" to be cited by code or a test that the file does not give. A worker will cite either the P entry, against the rule, or nothing.

B. **"A path that departs from a rule here has a defect" against walk's switched-off type check (line 7). Medium-high.** The core says that walk switches the type check off and that a program walk runs can be ill-typed (core lines 72, 76). This file marks some cases of walk running an ill-typed program as "Silent defect" with a row: R-416, R-893 and R-1385. It states others with no row and no defect label:

- line 49, P-156: "Walk checks no static types, so it runs the code without the bound";
- line 122: "Walk runs it", for a missing parameter type.

Line 122 even reads the other way round: the checker's refusal is the limit, since inference is not built (R-405). A worker cannot tell whether a walk acceptance of an ill-typed program is a defect to record.

C. **"The difference is a defect, not a rule" (line 7) does not say which side to fix. Medium.** Two passages state differences between the paths without saying which is correct:

- line 98, "Walk converts a value other than a numeral by its run-time type; the checker chooses statically", is stated as a rule, yet it is a difference between the paths;
- R-1008 (line 116) gives both behaviours and names neither as correct. The overflow example suggests that walk is wrong. Against that, the core (line 133) describes walk's behaviour as the rule.

D. **Scope of P-26 (line 5). Medium.** "The team's later decision wins over its earlier one" reads as a general rule for settling any conflict by date. That would pre-empt the core's trigger "a conflict … no decision of the curator says which one is correct" → explore (core line 155). It may instead apply only to the papers against the Working Draft.

The same passage also leaves `Specification/`'s status unclear. The revival revises it, so is it still one of "the team's sources" in the core's sense (core line 155)? CLAUDE.md and the core both cite it as the authority.

E. **"Build on it." (line 3). Low.** The referent is unclear: the fact alone, or the decisions too?

F. **"write the test as for a row" (line 9). Low-medium.** The core does not say what a row's test is. Presumably it is an `XXX` expected failure from `tests-writing.md`, but neither file says so here.

G. **"The overloading rules of `SKILL.md`" (line 15). Low.** It is a self-reference if this text joins the skill's core. The cross-references are bare filenames (`interpreter.md`, `compiler.md`), where the core writes `references/…`.

H. **"at every instantiation that the argument types allow" (line 15). Low-medium.** It is unclear whose instantiation is meant: the more specific declaration's, the other's, or both at once.

I. **P-152 example (line 17). Low-medium.** The passage never says why the whole tuple matters. At different instantiations, `P[\T1\]` and `Q[\T2\]` need not exclude, and the `Box` position rescues the case. A reader can take the example as ordinary per-position exclusion and miss the rule.

J. **"An abstract functional method is such an overload" (line 26). Medium.** The sentence reads as if being abstract is what brings in the Meet Rule. A worker may then give the method a body to escape it. The cause in the example is that `S` does not exclude `String`. It is also unclear whether `h(x: String)` is top-level or a second method of `S`.

K. **`override`, duplicates and `self` (lines 21, 38). Medium.** Three statements turn on what "parameter types" means:

- "Two functional methods with equivalent parameter types are duplicates, wherever `self` stands";
- "an `override` overrides … only if the inherited parameter types are strictly narrower";
- "To replace one at its own parameter types, declare it again without `override`."

Whether `self`'s type counts among the parameter types decides two things. It decides whether a subtype's redeclaration is a duplicate. It also decides whether an inherited method, whose `self` is wider, can ever be "strictly narrower".

"An `override` in a trait also overrides in every type below it" reads two ways too. It may mean that subtypes inherit the widened method, or that subtypes' own narrower declarations are overridden.

The section never says what "overrides" does to dispatch: the narrower inherited declaration stops running for its arguments.

L. **P-149 first bullet (line 23). Low.** "one method" sits under a heading about functional methods. It is unclear whether dotted methods are covered too.

M. **"`comprises` clause … that lists only `...`" (line 43). Low.** The core does not give this syntax.

N. **P-156, "in a generic of your own that runs under walk" (line 49). Low-medium.** The next sentence says that walk runs the code without the bound, so a reader wonders why walk-only code needs it. The passage is also silent on code checked against the prelude, which declares no `Index` (line 11).

O. **R-923 against the `SEQV` rule (lines 51-58). Medium.** By the rule as stated, a tuple compares element by element by `SEQV`, and a string compares by identity. On that reading, `(s, 1, 2, 3) = (t, 1, 2, 3)` being `false` is correct behaviour, yet the file calls it a defect. The intended rule, that a tuple's `=` is element-wise `=`, is never stated.

P. **P-48/P-51 on walk (line 64). Medium.** Line 3 says that a rule holds on both paths unless it names one. Yet the detail is in "The checker's gaps", and the core says that under walk an unfixed type parameter takes its bound (core line 133). If walk makes `mk()` a `BoxT[\Any\]`, dispatch to `takesBox64` fails, since generics are invariant. A worker cannot tell whether to rely on this rule under walk.

Q. **P-46, "a declaration whose parameter types are strict subtypes" (line 100). Medium.** The sentence does not say what they are strict subtypes of. The intended object is the parameter types of the declaration that fits the default type. Read as "strict subtypes of the default type", `k(5)` would not choose `NN32`. Only the `f(1.5)` example, with the knowledge that the number types are siblings, settles it.

R. **"number type" in two senses (lines 82, 92, 94, 96). Low-medium.** The term covers the eight library types and also "a program's own number type". Line 94 says that a folded constant "converts as a numeral does at a number type". Line 96 then excludes a program's own type, which reads as a contradiction until the second sense is noticed.

S. **Negated numeral (line 96). Low-medium.** "`-3` is the type's prefix `-` on the coercion's result for `3`" conflicts with "an expression of numerals alone folds" (line 94). If `-3` folds first, it is a constant whose default is `ZZ32`, which needs a coercion from `ZZ32`.

T. **Numeral coercion's static arguments (line 92). Low.** "converts as a numeral does where it stands … and is a `ZZ` where nothing fixes a type" differs from a numeral's own default of `ZZ32`. The sentence reads as half-contradicting itself.

U. **Low-bits functions (lines 102-106). Low.** "Keep the low bits" does not say whether `widen` and `big` sign-extend or zero-extend a negative value.

V. **R-1008 remedy (line 116). Medium.** "without a written static argument" implies the fix, but the file neither recommends it nor shows its syntax. See also C.

W. **`BIG MAX` over an empty generator (line 118). Low.** The passage says that it "still answers `R`", but not what it does when there are no elements.

X. **"Ambiguous coercion": "both paths stop" (line 98). Low.** It does not say whether they stop at check or load time, or at run time.

Y. **Terms the core does not give. Low-medium overall.**

- "expected type" (lines 64, 116) is used as a technical term and never defined.
- "meet" (line 26): the core defines only "join".
- "wrapping" and "saturating" operators (line 94).
- `typecase` (line 84).
- `Index` (line 49) is defined inline, but the core never mentions it.
- The others are defined inline or obvious: `HasRank`, `Ratio`, `simpleJoin`, `Maybe`, "load check", "Working Draft" and "promotion".

Z. **P-160 cited twice (lines 26, 82). Low-medium.** It is cited for the Meet Rule against the library's operators and for "declare a program's own number type below `Number`". The Numbers section never connects the two: a program's number type with its own `+` must also exclude `HasRank`, or be an object. A worker following only the Numbers section would be refused at load.

## 3. Repair history, or detail that changes no action and prevents no misunderstanding

I found no repair history. There are no "was fixed", earlier-batch or before-and-after passages. The P-N, R-N and F-N tags are live references, not history.

Detail that fails both of Astra's questions, or nearly does:

1. **The fold's numeric limits (line 94). Medium.** These are:

   - the exponent at most 4096, and exponent times base bits at most 65536;
   - `CHOOSE` with `min(k, n - k)` at most 4096 and `n` of at most 64 bits;
   - the full list of operators folded and left alone.

   The action is already fixed by "A test of run-time arithmetic needs a variable operand". The limits matter only to someone working on the fold itself, and they belong in the reference that covers the fold.
2. **"A function may be found unequal to another that behaves the same" (line 56). Low-medium.** It changes no action and prevents no misunderstanding.
3. **The most specific declaration runs, "not the first case written, as in a Scala or Haskell match" (line 15). Low.** The core already says that dispatch is on run-time types. The order point is marginal.
4. **"Inference of a parameter's type is not built (R-405)" (line 122). Low.** It gives the reason and the row. "Write every parameter type" already fixes the action.
5. **"`QQ` is a trait whose values are the value object `Ratio` (P-166)" (line 82). Low.** It changes no action that the file names. It might prevent constructing `QQ` directly.

Checked and kept, because each changes an action or prevents a misunderstanding:

- The quoted error messages, which let a worker recognise the case.
- The comparisons with Scala, Java and Haskell.
- The prelude's four gaps on line 11.
- R-1008's walk-side detail on fields, assignments and top-level variables.
- "Two string literals of one text are one object".
