# Cold read: climb-batch-38c orientation

Read: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md` (the core), and `explorations/compile-ladder/climb-batch-38c/orientation/orientation.md`. I opened nothing else. Line numbers refer to `orientation.md`.

## 1. What I would do differently, section by section

### Opening (lines 1-11)

- I would cite a sentence as the curator's decision only if it names a P-N. I would treat a sentence without one as a fact of the tree: I build on it, but I do not cite it as a decision. Limit: the section does not say how to cite such a fact (2.3).
- I would rank `Papers/` above the Working Draft (`Specification-1.0-frozen/`) by P-26. I would never copy a Working Draft example that `Specification/` marks "Not allowed". I would treat the team's notes, the team's tests and my own training as possibly right about the team's walk and wrong here. Limit: the section says nothing about `Specification/` against `Papers/` (2.4).
- When the paths disagree, I would record or fix a defect by `tests-writing.md`, "How a defect is recorded", and treat neither path as the rule. When no rule here decides the case, I would explore it.
- I would not take "walk runs it" or "it compiles" as proof that a program is valid. Before reshaping code to pass walk's load check, I would look the case up in `interpreter.md`, "What walk checks".
- I would treat an F-N cited in place of an R-N as a known defect.
- I would test a rule on the compiled path with `FORTRESS_LIBRARY=one`. This is my inference from "the rules hold for the one library"; the text does not say it outright. I would never patch the compiler's prelude for its missing `QQ`, `Index`, `=` over `Any` or `/`.

### Dispatch and overloading (13-30)

- I would accept overloads that differ only in their static-parameter bounds, and judge them by declared domains. I would check the more specific declaration's return type at every instance.
- I would expect the most specific declaration to run, whatever the textual order, unlike a match.
- I would never declare these:
  - two functional methods with equivalent parameter types, whatever position `self` takes;
  - one method that is both abstract and has a body at the same types in one trait.
- When an object inherits an abstract functional method from one trait and its body from another, I would declare the method in the object.
- For a program trait with its own functional `+`, `-`, `MIN` or `MAX`, I would do one of these:
  - add `excludes { Number }`;
  - add `excludes { HasRank }` if the trait extends `Number`;
  - move the operator into an object.

  I would run such a program under walk, because the checker misses the clash with the library's operator (R-918). Limit: only those four operators are named.
- P-152 (line 17) changes nothing I would do, except open `interpreter.md`.

### Traits and objects (32-58)

- I would check the exclusion rule with the compiled checker, because walk runs a type that breaks it (R-416).
- I would use `override` only to widen: it overrides only an inherited declaration whose parameter types are strictly narrower. To replace a method at the same types, I would redeclare it without `override`. I would never put a Java-style `override` in the library, because under walk it stops every program.
- I would feel free to define an inherited abstract method with several bodies that together cover its parameter types (P-147).
- In a self-typed trait, I would use `self` as `X` with no cast. I would make sure every type that extends `T[\A\]` is an `A`, because walk does not check this (R-893).
- I would bound every index parameter `I extends Index`. I would index only with `ZZ32` and convert other integers first. I would read `m[i, j]` as one tuple index.
- I would never rely on the default `=` (`SEQV`) in two cases: a value object that holds strings or other reference objects, and tuples longer than three (R-923). I would give the type an `=` or compare the parts.
- I would write `≣`, `SEQV` or `===` for strict equivalence, and use `≡` and `≢` only on booleans.
- I would use `<` on pairs, triples and lists only where the element types are ordered.

### Static parameters, `where` clauses and sizes (60-76)

- P-48 adds nothing to the core (3.1).
- I would write each symbolic size product in one fixed order everywhere, because `s0 s1` does not match `s1 s0`.
- I would use only the three built `where` forms, and rely on none of these:
  - conditional extension steering run-time dispatch (R-774);
  - the checker treating any other `extends ... where` as conditional (F-255);
  - walk enforcing a method's condition on a dotted call (R-777, R-1313).

### Numbers (78-110)

This section changes the most.

- I would never write `Int`, `Long`, `Float`, `BigNum` or `UnsignedLong`. I would write the catch-all `typecase` arm as `x: Any =>`, and check that every name in a tuple arm names a type (R-1064).
- I would never extend `ZZ32`, `ZZ64`, `ZZ`, `NN32`, `NN64`, `RR32` or `RR64`. I would put a program's own number type below `Number`.
- I would never write an exponent in a numeral; I would write the decimal out.
- Where I want a type other than the default, I would give the numeral a typed place. An untyped binding fixes the default for good: `x = 0.1` stays `RR64`.
- In a test of run-time arithmetic, I would always include a variable operand, because numerals alone fold exactly.
- For a program's own number type, I would write:
  - a numeral coercion, to take numerals;
  - a coercion from `ZZ32` or `QQ`, to take folded constants;
  - a prefix `-`, to take negated numerals.
- I would write each lossy conversion out, such as `x.asRR64` for a `ZZ64`.
- I would expect a generic call to promote to the narrowest common coercion target. I would expect a numeral to choose a strictly more specific overload, such as `NN32` over `Any`, but never a sibling.
- For integer conversions, I would use a checked getter (`.asZZ32` and the others) where overflow must raise. I would use `narrow`, `widen`, `signed`, `unsigned` or `big` where the value should wrap. From a `ZZ`, I would use only a getter.
- I would never write arithmetic generic over `T extends Number`. I would declare it once for each number type instead.
- Before comparing numbers of two types that have no coercion between them, I would convert one. Otherwise `=` answers `false` with no error.
- I would never raise an integer base to a negative exponent; I would use a float or `QQ` base instead.
- I would use `DIV` for integer division, and expect `/` on two integers to give a `QQ`. For a float result, I would make one operand a float.

### Reductions and comprehensions (112-116)

- In a program for both paths, I would write the static argument of `SUM`, `PROD`, `BIG MAX` and `BIG MIN` when the value goes to any of these places (R-1008):
  - a method's return;
  - a field;
  - a top-level variable;
  - an assignment.
- I would declare `simpleJoin` at `R`, never at `Any` and never untyped, and not copy the team's tests.

### Implementation limits (118-122)

- I would write every parameter type.
- Under walk, I would avoid `[:b:c]` (R-609) and write the left end out. That workaround is my own inference; the text gives none.

## 2. Passages that would send a worker wrong, read two ways, or use a term the core does not give

2.1 **Lines 3 and 7: rules for one path against P-180.** Confidence: high.
- Line 3 says "A rule holds on both paths unless it names one". Line 7 says "Where the two paths differ, the difference is a defect, not a rule (P-180)". These two sentences contradict each other.
- Several differences between the paths appear without an R-N or a "Silent defect" label:
  - line 47: "Walk runs the code without the bound; the checker refuses it";
  - line 96: "Walk converts a value other than a numeral by its run-time type; the checker chooses statically";
  - line 86: "The checker refuses statically, and walk when the place runs";
  - line 120: "Walk runs it, except in a method that implements an abstract one";
  - line 7: "Walk's load check also refuses some valid programs".
- A worker cannot tell which of these to record as defects. Recording them opens duplicate or needless rows. Some, such as an error found statically on one path and at run time on the other, follow from walk switching the checker off (core, phase 5).
- Fix: state that a difference only in when an error appears is not a defect. Give each other difference its R-N, or call it accepted.

2.2 **Line 3: which sentences a P-N covers.** Confidence: medium-high.
- Read strictly, only a sentence that itself names a P-N is a decision. Line 15's return-type sentence, line 88's defaults and line 92's examples sit under a P-N lead but name none. Are they facts or decisions?
- Line 34, "Only the compiled checker refuses ... (P-43, P-97)", puts P-numbers on a statement about walk's gap. A worker could cite P-43 for walk's behaviour.
- Fix: say that a P-N in a paragraph's bold lead covers the whole paragraph.

2.3 **Line 3: "do not cite it as a decision".** Confidence: medium.
- The core's citable sources are the brief, an entry of the record, and a primary source. The skill is none of these, and `sources.md` is barred for tasks.
- So a worker who builds on an unnumbered fact has nothing to cite.

2.4 **Line 5: the ranking of the sources.** Confidence: medium.
- `CLAUDE.md` judges the revival by `Specification/` and `Papers/`. The orientation ranks only `Papers/` above the frozen Working Draft.
- No rule says which wins when `Specification/` disagrees with `Papers/`.
- The text does not say who revised `Specification/`. If the revival did, it is not "one of the team's sources" in the core's definition of a conflict.
- "Examples that ... marks 'Not allowed': they break the exclusion rule" reads as if every "Not allowed" mark is about exclusion.

2.5 **Line 9: what "Silent defect" means.** Confidence: medium.
- It is defined as "gives no error". Yet R-1008 raises `IntegerOverflow` under walk (line 114), and walk refuses R-918's pair at load (line 24).
- R-1064 (line 82) gives "no message" but carries no label, so a worker who scans for the marker misses it.
- The definition says "a line that opens", but R-893 and R-1017 sit mid-paragraph, and F-255, R-774 and R-777 are list items.
- Fix: "gives no error on at least one path".

2.6 **Lines 17 and 38: rules for both paths whose detail is in `interpreter.md`, "What walk checks".** Confidence: medium.
- "Exclusion is read over the whole tuple of parameter types" and "A `comprises` clause speaks of values" cannot be acted on as written.
- The core's lists of parts for compiled-path work do not include `interpreter.md`, so a checker worker never reads the detail.

2.7 **Lines 92-94, with core phase 4: what a folded constant is.** Confidence: medium.
- Core phase 4 says the fold gives "a numeral, a quotient of two numerals or a boolean". Line 92 says the constant "converts as a numeral does at a number type".
- Line 94 says a program's own number type takes the constant only through a coercion from its default type, not through a numeral coercion.
- "Number type" can mean the library's eight types or any type below `Number`. The core's word "numeral" suggests that a numeral coercion applies.

2.8 **Line 94: "A negated numeral, as `-3`, is the type's prefix `-` on the coercion's result for `3`".** Confidence: medium.
- Line 92 says the fold covers the arithmetic operators. A worker cannot tell whether `-3` folds first, which would require a coercion from `ZZ32`.
- It is also unclear whether this applies to library types, as in `u: NN32 = -3`.

2.9 **Line 64: sizes compared by their written form.** Confidence: medium-low.
- This is stated as decision P-55, but its detail is under `compiler.md`, "The checker's gaps". Is `s0 s1 ≠ s1 s0` the rule, or a gap to record?

2.10 **Line 47: `Index` bounds.** Confidence: medium-low.
- The text says to write `I extends Index` in code "that runs under walk". The next sentence says walk runs the code without the bound, so the reason it gives undercuts itself.
- "The checker refuses it" does not say against which library. Line 11 says the prelude lacks `Index`.

2.11 **Line 36: `override`.** Confidence: medium-low.
- For a functional method, `self`'s type differs in each declaring type. So "at its own parameter types" leaves open which types are compared.
- The paragraph has no P-N, so it is unclear whether this is a decision or a fact of the tree.
- "An `override` in a trait also overrides in every type below it" reads either as obvious, or as also overriding a declaration that a subtype gets from another trait.

2.12 **Line 80: `QQ` is a trait, unlike the seven objects.** Confidence: medium-low.
- May a program's own type extend `QQ`? "Below `Number`" leaves this open.
- P-160 is cited both here and for the Meet Rule (line 24).

2.13 **Line 82: R-1064.** Confidence: medium-low.
- Only "under walk" is given; the compiled path's behaviour is not stated. See also 2.5.

2.14 **Line 102: `widen` "keeps the low bits".** Confidence: medium-low.
- The text does not say whether a negative `ZZ32` sign-extends.
- Line 104, "the only low-bits function on `ZZ`", can mean taking a `ZZ` or giving one. No function to wrap a `ZZ` is offered.

2.15 **Line 114: "write the static argument there".** Confidence: medium-low.
- No syntax is shown, and the core never shows a reduction's static argument. Is it `SUM[\RR64\][j <- 0#4] ...`?

2.16 **Line 116: elements lifted to `Maybe[\R\]`, beside "`simpleJoin` takes and answers `R`".** Confidence: medium-low.
- The text does not say where `Maybe` appears, or what `BIG MAX` over an empty generator gives.

2.17 **Line 92: "`||` of string literals folds".** Confidence: low.
- The core's string concatenation is juxtaposition, `"a" "b"`. Does that fold too, and so give one object under P-171?

2.18 **Line 122: R-609.** Confidence: low.
- `l` is not defined; it is presumably the axis's left end.
- The compiled path's behaviour is not stated, and no workaround is given.

2.19 **Line 9: "test it as one with a row".** Confidence: low.
- The action is vague. Does it mean an `XXX` expected failure that cites the F-N?

2.20 **Line 96: "both paths stop, 'Ambiguous coercion'".** Confidence: low.
- Under walk, it is unclear whether this happens at load or when the call runs.

**Terms the core does not give.**

| Term | Line | Where it stands |
|---|---|---|
| "meet" | 24 | Not defined. The core defines join, not meet. Line 45's "intersection type" hints at it. Low. |
| "nest" | 24 | Not defined; presumably "one is strictly more specific". Low. |
| "instance" | 15, 47 | The core says "instantiation". Low. |
| "dotted call" | 76 | The core has only "a dotted and a functional method". Low. |
| `AssociativeReduction`, `simpleJoin`, a reduction's "identity", `BIG //`, `Maybe` | 116 | Partly explained. Low. |

These terms are defined where they first appear, and work: Working Draft, `Specification-1.0-frozen/`, revised specification, declared domain, Meet Rule, self-typed, indexed type, `HasRank`, `SEQV`, conditional extension, numeral coercion, promotion, checked getter, low-bits function, place.

## 3. Detail that changes no action and prevents no misunderstanding

3.1 **Line 62, P-48.** Confidence: high.
- It repeats the core's sentence at `SKILL.md` line 133 word for word; only the P-number is new.
- Fix: cut it, or put "(P-48)" in the core.

3.2 **Line 17, P-152.** Confidence: medium.
- It is a bold claim with a pointer, and changes no action as written.
- Fix: say in one sentence what a worker writes differently, or reduce it to a pointer.

3.3 **Line 38, first clause: "A `comprises` clause speaks of values (P-60)".** Confidence: medium.
- Same as 3.2. The second clause, P-147, is actionable.

3.4 **Line 80, first sentence: "The number types are flat siblings (P-43)".** Confidence: low.
- It repeats the core's "Numbers are siblings, not a tower". The rest of the paragraph is new.

3.5 **Line 15: "which the Working Draft refuses".** Confidence: low.
- This is history. Line 5 already says not to follow the Working Draft.

3.6 **Line 84: the parts of a numeral type (`n`, `m`, `r`, `v`, and the `3.125` example).** Confidence: low.
- Only someone who writes a numeral coercion acts on these (line 90). Everyone else needs only "no exponent" and "no numeral value at run time".
- Fix: move the passage next to line 90 rather than cut it.

3.7 **Line 120: "Inference of a parameter's type is not built (R-405)".** Confidence: low.
- "Write every parameter type" already carries the action. This sentence keeps only the row's citation.

3.8 **Line 11: the list of rules the prelude lacks.** Confidence: low.
- This status detail expires at the switch-over and is held in `compiler.md`. The action is to use `FORTRESS_LIBRARY=one` and not fix the prelude. Keep the list only if it is meant to help diagnose a refusal.

I found no repair history. The file states rules, not how they came about.
