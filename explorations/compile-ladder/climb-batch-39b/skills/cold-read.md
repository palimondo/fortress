# Cold read: fortress-repo, base 213d7617d

The skill: `fortress-repo`, read as a worker new to the repository. The parts read: `references/compiler.md`, `references/interpreter.md`, `references/library.md`, `references/records.md` and `references/revival-changes.md`. Each line number below is a line of the part at `HEAD` (e494283fe). `references/sources.md` also changed since the base, but the task does not name it, so this read does not judge it.

## 1. The lint's output

Command, from `/home/user/fortress`:

    python3 explorations/coordinator/tools/skills-lint.py --since 213d7617d .claude/skills/fortress-repo/references/compiler.md .claude/skills/fortress-repo/references/interpreter.md .claude/skills/fortress-repo/references/library.md .claude/skills/fortress-repo/references/records.md .claude/skills/fortress-repo/references/revival-changes.md

Output: none. Exit status 0. So the lint has no hits.

## 2. What I would do differently, section by section

### compiler.md, "Traps of the compiled path", the bullet on numerals and sizes (lines 150-154)

- I would no longer bind a numeral to a variable before I use it as a `typecase` selector. I would no longer bind a numeral before I end a `label` block with it. I would no longer expect `Infinity` from a radix-point numeral that rounds to an infinity.
- On the compiled path, I would delete a `typecase` clause at a trait that the selector's number type excludes.
- Limits: the bullet does not say whether walk refuses that clause too, or whether the refusal is a defect. The bullet now stands under "Numerals and sizes depart", but it is about neither (flag 1).

### compiler.md, "The checker's gaps", the bullet on a `comprises` clause at a `where`-clause variable (line 189)

- On the compiled path, I would no longer avoid passing a value of such a trait, at a size variable, where a listed type is expected.
- Limits: as before, the three departures R-751, R-752 and R-756.

### interpreter.md, "How walk evaluates a program" (lines 14 and 39-45)

- Under walk, a generic call written as another call's argument does not get its static arguments from that call's parameter type. So I would write the static argument (R-705). I cannot tell whether walk uses a typed binding's type (flag 3).
- I would no longer work around walk's join of tuple or varargs elements. I would no longer avoid an array literal assigned to a variable of array type. I would no longer expect `Infinity` from an overflowing radix-point numeral.
- For `pick(i, b)` beside a generic `pick`, walk stops with 'Ambiguous coercion' (R-1359). The rules run the more specific declaration, so a test asserts that, as an `XXX` test. Limit: I cannot tell which instance of the generic declaration the case means (flag 4).

### library.md, "The curator's decisions on the library", the bullet on pairs, triples and lists (line 29)

- Under walk, I would no longer avoid comparing pairs whose elements at one position are numbers of two run-time types, as `(1,2) < (1,2.5)`.
- Walk still orders every list, where the checker orders a list only where `E extends StandardTotalOrder[\E\]` (R-774).

### records.md, "Writing to the record", adding a row (line 112)

- When I add a ledger row, I would cite no FACTS or POSITIONS entry in it. I would state a decision of the curator in words.
- Limits: I cannot tell whether the rule also holds for `note` and `rewrite` (flag 5). I cannot tell which decision "each decision that it needs" means (flag 6).

### revival-changes.md, the opening paragraphs (lines 3-9)

- When I cite a sentence without a `P-` number, I would cite the code or a test that shows it, not a POSITIONS entry. I would have to search for that code or test, and SKILL.md lets me cite a FACTS entry instead (flag 7).
- Before I explore a case that no rule decides, I would look for its ledger row.
- If walk refuses a program, I would look in `interpreter.md`, "What walk checks", before I change the program or walk.
- For a defect cited by an `F-` entry, I would write its test as for a row and cite the entry. I cannot tell whether this asks for a test whenever I meet such a citation (flag 9).

### revival-changes.md, "Dispatch and overloading" (lines 17 and 24)

- I would accept `o[\T\](x: P[\T\], b: Box[\T\])` beside `o[\T\](x: Q[\T\], b: Box[\T\])` where `P[\T\] excludes { Q[\T\] }`.
- The Meet Rule passage says the same thing as before, in other words.

### revival-changes.md, "Traits and objects" (lines 38 and 47)

- I would not list each direct subtype in a `comprises` clause.
- I would define an inherited abstract method by bodies at or below its parameter types that together cover them.
- I would write `I extends Index` in a generic of my own, because walk runs the code without the bound and the checker refuses it.

### revival-changes.md, "Numbers" (lines 80, 84, 92, 106 and 110)

- I would extend no type from one of the seven number objects.
- I would read `||` as string concatenation.
- I would expect `=` between a `ZZ32` and an `RR64` to compare through the coercion, if I read line 106 one way (flag 14).
- `DIV` behaves as before; only the words "on both paths" went.
- I have lost the worked example of `n`, `m`, `r` and `v` for `3.125` (flag 13).

### revival-changes.md, "Reductions and comprehensions" (lines 114 and 116)

- I would know that `SUM` without a static argument, at a method's declared `RR64` return type, overflows under walk over `ZZ32` elements of 2^30, and sums in `RR64` on the checked path. A field and an assignment do the same under walk, and a top-level variable "stops the load".
- The section no longer tells me what to write in a program for both paths (flag 15).
- For a reduction of my own without an identity, I would extend `AssociativeReduction[\R\]` and declare `simpleJoin` at `R`.

### revival-changes.md, "Implementation limits" (line 122)

- I would read `[:b:c]` as upper bound `b` and stride `c`, counted from the left. Walk gives `"bd"` for `"abcdef"[:3:2]` (R-609).

## 3. The flags

### compiler.md

**Flag 1. compiler.md:154.**
- Passage: "The checker refuses as unreachable a `typecase` clause at a type that the selector's static type excludes. A number type is an object, so it excludes every trait that it does not extend, as a program's trait `Shape` for `x: ZZ32` (ledger R-1081). Delete such a clause: no value of the selector's type can take it."
- Kind: a sentence that reads two ways.
- Problem: the bullet stands under "Numerals and sizes depart from `revival-changes.md` ... in these ways", but it is about neither numerals nor sizes. It cites a ledger row, as a defect, yet tells the worker to delete the clause, as if the refusal were right. So a worker who tests the case cannot tell whether to assert the refusal or, as an `XXX` test, the acceptance. It also cannot tell what walk does with the clause.
- Confidence: medium.
- Fix: move it out of the numerals list, as a bullet of its own in "Traps of the compiled path", and say whether it departs from the rules. For example: "- The checker refuses as unreachable a `typecase` clause at a type that the selector's static type excludes. A number type is an object, so it excludes every trait that it does not extend, as a program's trait `Shape` for `x: ZZ32` (ledger R-1081). Delete such a clause: no value of the selector's type can take it." Then add one sentence that says whether walk refuses the clause, and how a test asserts the case.

**Flag 2. compiler.md:152-153, the deleted bullet on R-980 (and interpreter.md:42-43, the same deleted bullet).**
- Passage (deleted): "A numeral with a radix point at a place that fixes no type, which rounds to an infinity at `RR64`, gives `Infinity`, as under walk (ledger R-980). The rules refuse it, as at a place that fixes a type (P-173, F-342)."
- Kind: a gotcha that the change leaves out.
- Problem: the deleted bullets were the only statement of the rule for a place that fixes no type. `revival-changes.md:86` states the refusal only for a place that fixes a type, and line 88 gives the default `RR64` with no word on an infinity. So a worker who writes a test of such a numeral at an untyped binding cannot tell whether to expect a refusal or `Infinity`.
- Confidence: low.
- Fix: add the rule to `revival-changes.md:88`: "A numeral with a radix point that rounds to an infinity at its default, `RR64`, is refused too, as at a place that fixes a type."

### interpreter.md

**Flag 3. interpreter.md:14.**
- Passage: "Walk fixes no static argument by the expected type of a call's argument, so `takesBox64(mk())` fails, 'got arg BoxT[\Any\]' (ledger R-705)."
- Kind: a sentence that reads two ways.
- Problem: the earlier text said "by an expected type". The narrowed text implies that walk does fix static arguments by some other expected type, but it does not say which. So a worker cannot tell whether `b: BoxT[\ZZ64\] = mk()` instantiates `mk` at `ZZ64` under walk (`revival-changes.md:62`, P-48).
- Confidence: low.
- Fix: name the expected types that walk uses, or state the case that the row holds: "Walk does not take a generic call's expected type from the parameter type of an enclosing call (P-51), so `takesBox64(mk())` fails, 'got arg BoxT[\Any\]' (ledger R-705)." Then add one sentence on a typed binding.

**Flag 4. interpreter.md:45.**
- Passage: "With coercion only, walk stops with 'Ambiguous coercion' where a generic declaration's instance has a more specific declaration's parameter types (ledger R-1359)."
- Kind: a sentence that reads two ways.
- Problem: the change deleted "at the call". A generic declaration has many instances, and one of them nearly always has the other declaration's parameter types. So the worker cannot tell whether the case is that instance, or the instance that the call selects. It then cannot tell which of its own calls meet the defect.
- Confidence: medium.
- Fix: "With coercion only, walk stops with 'Ambiguous coercion' where the call's instance of a generic declaration has a more specific declaration's parameter types (ledger R-1359)."

### library.md

No flag. The change at line 29 deletes a departure and changes "in two ways" to "in one way". Both read correctly.

### records.md

**Flag 5. records.md:112.**
- Passage: "Cite no FACTS or POSITIONS entry in the row."
- Kind: a gotcha that the passage leaves out.
- Problem: the rule stands only in the steps to add a row. A worker who adds a note with `$L note` (line 117), or writes a row's new line with `rewrite` (line 118) or `split` (line 119), finds no such rule there, and cites an entry. It also cannot tell whether to remove a citation that a row it rewrites already holds.
- Confidence: medium.
- Fix: delete the sentence from step 2, and put one rule before "To add a row:": "In a row, its notes included, cite no FACTS or POSITIONS entry. Where a row rests on a decision of the curator, state the decision in words."

**Flag 6. records.md:112.**
- Passage: "State in words each decision that it needs."
- Kind: a sentence that reads two ways.
- Problem: "each decision that it needs" can mean the curator's decision that the row's claim rests on, or a decision that the row's repair still needs. A worker could write an open question into the row, or restate a POSITIONS entry.
- Confidence: medium.
- Fix: "Where the row rests on a decision of the curator, state the decision in words." (This is the second sentence of the fix to flag 5.)

### revival-changes.md

**Flag 7. revival-changes.md:3.**
- Passage: "A sentence without one states a fact of the tree. Build on it, and cite the code or a test that shows it, not a decision."
- Kind: a sentence that reads two ways.
- Problem: most such sentences give no file or test, so a worker who cites one must search the tree for it. SKILL.md, "Rules for every task", lets a worker cite "an entry of the record", so the worker cannot tell whether a FACTS entry may stand for the code or the test. "not a decision" can also attach to "a test" and not to "cite".
- Confidence: medium.
- Fix: "Build on it. When you cite it, cite the code, a test or a FACTS entry that shows it, never a POSITIONS entry."

**Flag 8. revival-changes.md:7.**
- Passage: "If no rule here decides the case and no row holds it, explore it."
- Kind: a term not defined where it is used.
- Problem: "row" is defined on line 9, after this use. A worker reading line 7 can read "row" as a row of some table in the part.
- Confidence: low.
- Fix: "If no rule here decides the case and no ledger row holds it, explore it."

**Flag 9. revival-changes.md:9.**
- Passage: "A FACTS entry (F-N) cited in place of a row names a known defect too. Write its test as for a row, and cite the entry."
- Kind: a sentence that reads two ways.
- Problem: "Write its test" reads as an order to write a test for each such entry that the worker meets. The intended rule is likely conditional: when you test that defect, write the test as for a defect with a row.
- Confidence: low.
- Fix: "When you test such a defect, write the test as for a defect with a row, and cite the entry where you would cite the row."

**Flag 10. revival-changes.md:17.**
- Passage: "A value has at most one instance of a generic type, so `o[\T\](x: P[\T\], b: Box[\T\])` beside `o[\T\](x: Q[\T\], b: Box[\T\])` is valid where `P[\T\] excludes { Q[\T\] }`."
- Kind: a sentence that reads two ways.
- Problem: the "so" skips the step that makes the pair valid: `Box[\T\]` at the same position forces one `T` for both declarations. Without it, a worker cannot apply the rule to a pair of its own. The example also stands, nearly word for word, in `interpreter.md:77`.
- Confidence: low.
- Fix: "A value has at most one instance of a generic type. So in `o[\T\](x: P[\T\], b: Box[\T\])` beside `o[\T\](x: Q[\T\], b: Box[\T\])`, the argument for `b` gives both declarations one `T`, and the pair is valid where `P[\T\] excludes { Q[\T\] }`."

**Flag 11. revival-changes.md:38.**
- Passage: "**A `comprises` clause speaks of values (P-60).**"
- Kind: a sentence that breaks the part's register.
- Problem: a thing is the subject of a verb of agency, in a coined phrase. The worker must read the next sentence to learn what the phrase means.
- Confidence: low.
- Fix: "**A `comprises` clause lists types that hold every value of the trait (P-60).** So, unlike Java's `permits`, the clause need not name each direct subtype." (`interpreter.md:71` holds the same phrase, outside the change.)

**Flag 12. revival-changes.md:38.**
- Passage: "**Bodies at or below an inherited abstract method's parameter types that together cover them define it (P-147).**"
- Kind: a sentence that reads two ways.
- Problem: "that together cover them" can attach to "Bodies" or to "parameter types". "Bodies at or below" a type is also short for "bodies whose parameter types lie at or below". The worker must parse the sentence twice to find the rule.
- Confidence: low.
- Fix: "**Bodies define an inherited abstract method where their parameter types lie at or below the method's and together cover them (P-147).**"

**Flag 13. revival-changes.md:84, the deleted example.**
- Passage (deleted): "So `3.125` is a `RadixPointNumeral[\4, 3, 10, 3125\]`."
- Kind: a gotcha that the change leaves out.
- Problem: this was the one worked instance of `n`, `m`, `r` and `v`. A worker who writes a `where` clause on a radix-point numeral coercion (`library.md:24`) must know whether `v` holds the digits before the point and whether `n` counts them. The text alone, "`v` is the digits read as one integer", leaves that to inference.
- Confidence: low.
- Fix: restore the sentence after "in that radix": "So `3.125` is a `RadixPointNumeral[\4, 3, 10, 3125\]`."

**Flag 14. revival-changes.md:106.**
- Passage: "Two numbers of different types are `=` only where a coercion carries one into the other, as a `ZZ32` and a `ZZ64` or an `RR64`."
- Kind: a sentence that reads two ways.
- Problem: "a `ZZ32` and a `ZZ64` or an `RR64`" can mean the pair (`ZZ32`, `ZZ64`) or a lone `RR64`. It can also mean a `ZZ32` beside either type. The next sentence says a `ZZ64` against an `RR64` is `false`, so the worker must work out the intended pairs.
- Confidence: medium.
- Fix: "... as a `ZZ32` and a `ZZ64`, or a `ZZ32` and an `RR64`."

**Flag 15. revival-changes.md:114.**
- Passage (deleted from the end of the paragraph): "In a program for both paths, write the static argument there."
- Kind: a gotcha that the change leaves out.
- Problem: the paragraph now states a silent defect and gives no action. A worker who writes `SUM` at a declared `RR64` field, method or assignment in a program for both paths gets a different sum on each path, with no error. No other part tells a program to write the static argument here: `library.md:26` says so only for the library.
- Confidence: high.
- Fix: restore the sentence at the end of the paragraph: "In a program for both paths, write the static argument there."

**Flag 16. revival-changes.md:114.**
- Passage: "For `meth(): RR64 = SUM[j <- 0#4] huge(j)`, over `ZZ32` elements of 2^30, walk raises `IntegerOverflow`, and the checker sums in `RR64`."
- Kind: a sentence that reads two ways.
- Problem: the example does not say that `meth` is a method. Read as a top-level function, it contradicts the sentence before: walk takes a top-level function's return type, and does not overflow. A worker who copies the example to the top level sees no defect.
- Confidence: low.
- Fix: "For a method `meth(): RR64 = SUM[j <- 0#4] huge(j)` of an object, over `ZZ32` elements of 2^30, walk raises `IntegerOverflow`, and the checker sums in `RR64`."

**Flag 17. revival-changes.md:114.**
- Passage: "Under walk, a field and an assignment overflow in the same way, and a top-level variable stops the load."
- Kind: a term not defined where it is used.
- Problem: "stops the load" can mean that walk refuses the program at load, by a check, or that the overflow raises while walk evaluates the top-level variable at load. The worker cannot recognise the failure, because the sentence gives no message.
- Confidence: medium.
- Fix: give the cause and the message: "Under walk, a field and an assignment overflow in the same way. At a top-level variable, the overflow raises when walk loads the program: '<message>'." The writer puts in the message that the run prints.

## 4. The undefined terms

- "row": revival-changes.md:7. The part defines it on line 9, after this use.
- "stops the load": revival-changes.md:114.

## 5. The gotchas

- A worker who writes `SUM` without a static argument at a declared `RR64` field, method or assignment, in a program for both paths, is no longer told to write the static argument. The two paths then sum in different types with no error (revival-changes.md:114).
- A worker who adds a note to a row, or writes a row with `rewrite` or `split`, cites a FACTS or POSITIONS entry, because the rule against it stands only in the steps to add a row (records.md:112).
- A worker who tests a radix-point numeral that rounds to an infinity at a place that fixes no type finds no rule for it, since the change deleted the only statement (compiler.md:152-153, interpreter.md:42-43; revival-changes.md:86-88).
- A worker who tests the case of R-1081 cannot tell whether to assert the refusal or, as an `XXX` test, the acceptance (compiler.md:154).
- A worker who writes a `where` clause on a radix-point numeral coercion must infer `n` and `v` without the deleted example (revival-changes.md:84).
- A worker who copies the `meth()` example as a top-level function sees no overflow under walk (revival-changes.md:114).

## 6. The count

- Flags: 17. High: 1 (flag 15). Medium: 7 (flags 1, 4, 5, 6, 7, 14, 17). Low: 9 (flags 2, 3, 8, 9, 10, 11, 12, 13, 16).
- Lint hits: 0.
