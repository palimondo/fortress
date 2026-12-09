# Cold read 2 of the orientation

Read: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md` (the core), and `explorations/compile-ladder/climb-batch-39b/orientation/orientation.md`. Nothing else was opened. Line numbers are the orientation's.

## 1. What I would do differently, section by section

### Preamble (lines 1-11)

- When two team sources conflict, I would take the type papers over the Working Draft (`Specification-1.0-frozen/`) by P-26. I would not copy a Working Draft example that `Specification/` marks "Not allowed". I would not trust an old team note, a team test or my own training about walk.
- I would treat any departure of a path from a rule here as a defect, and any difference between the paths as a defect (P-180). I would record or fix it by `tests-writing.md`. If neither a rule nor a ledger row covers a case, I would switch to exploring.
- I would not take a program's acceptance by one path as proof that it is valid. If walk refuses a program, I would look in `interpreter.md`, "What walk checks", before I change the program or walk.
- I would cite a sentence that names a P-N as a curator's decision. For any other sentence I would cite code or a test.
- I would compile with `FORTRESS_LIBRARY=one` whenever a rule here matters. Without it the prelude lacks `QQ`, `Index`, `=` over `Any`, `/` except at `RR64`, and some conversions and powers. I would never patch those gaps in the prelude.
- Limits: the preamble does not say which source wins between `Specification/` and `Papers/`, only that the papers beat the Working Draft.

### Dispatch and overloading (lines 13-30)

- I would allow overloads that differ only in the bounds of their static parameters (P-45). I would check them against the core's overloading rules using their declared domains, and check the Return Type Rule at every instance. I would expect the most specific declaration to run, whatever the order the declarations are written in.
- I would read exclusion over the whole tuple of parameter types when a static parameter is shared (P-152).
- I would not declare two functional methods with equivalent parameter types in different traits, with `self` in different positions. I would not declare a method both abstract and with a body at the same types. In an object that gets an abstract method from one trait and its body from another, I would declare the method in the object itself (P-149).
- I would give my own trait that declares a functional `+`, `-`, `MIN` or `MAX` one of three things: `excludes { Number }`, or `excludes { HasRank }` if it extends `Number`, or the operator declared in an object instead. If the checker accepts such a trait, I would not take that as proof (R-918).
- Limits: the list names only these four operators. I would not know whether juxtaposition or `*` between an array and a number poses the same trap.

### Traits and objects (lines 32-58)

- I would test the exclusion rule with the compiled checker, because walk runs types that break it (R-416).
- I would write `override` only to widen parameter types. To replace a declaration at the same parameter types, I would declare it again without `override`. I would never put a Java-style `override` in the library, because under walk it stops every program.
- I would let a `comprises` clause list fewer than all the direct subtypes (P-60). I would define an inherited abstract method by bodies at narrower types that together cover it (P-147).
- In a self-typed trait I would use `self` as `T[\X\] ∩ X`, with no cast (P-146). I would make every type that extends `T[\A\]` an `A`, and test that with the checker, because walk does not check it (R-893).
- I would bound every index parameter with `I extends Index` and index only with `ZZ32` or a tuple of `Index` types (P-156). I would convert a `ZZ64` index first.
- I would remember that `=` defaults to `SEQV` (P-168). A value object that holds strings needs its own `=`. A tuple of four or more elements compares by `SEQV` (R-923). I would not use `≡` for identity.
- I would not sort pairs, triples or lists unless their element types are ordered (P-154).

### Static parameters, `where` clauses and sizes (lines 60-76)

- On the checker, I would expect an argument call such as `mk()` to take its static argument from the enclosing call's parameter type (P-48, P-51). Under walk I would write the static argument out, because walk fails the call with 'got arg BoxT[\Any\]' (R-705). The passage does not say this remedy; I inferred it.
- I would write symbolic size products in the same order everywhere (P-55).
- I would use only the three built `where` forms (P-151). I would not rely on a conditional extension at run time, because walk and the runtime apply it at every instance (R-774). I would not rely on a `where` clause other than `T extends Trait` alone under `extends` (F-255). I would not rely on walk to check a method's condition on a dotted call (R-777, R-1313).

### Numbers (lines 78-110)

- I would use only the eight number types: no `Int`, `Long`, `Float`, `BigNum` or `UnsignedLong`. A catch-all `typecase` arm would be `x: Any =>`, and I would check every name in a tuple arm (R-1064). I would declare my own number type below `Number`, never below one of the seven value objects.
- I would write decimals without an exponent.
- I would expect a numeral to convert exactly at a typed place, to be refused when out of range, and to take its default elsewhere. The default stays the value's type, so `x = 0.1` is an `RR64` for good.
- For my own number type I would declare a numeral coercion for bare numerals, and also coercions from `ZZ32` or `QQ` for folded constants such as `2 + 3` and `10/20`. I would give it a prefix `-` for negative numerals.
- In a test of run-time arithmetic I would make at least one operand a variable, because expressions of numerals alone fold exactly.
- I would write lossy conversions out, for example `x.asRR64` for a `ZZ64`. I would expect a generic call to promote to the narrowest common type, and "Ambiguous coercion" where no declaration is more specific.
- I would expect `k(5)` to pick `k(x: NN32)` over `k(x: Any)`, and I would not rely on `g(5)` beside a generic `g[\T\]` (R-1017).
- For integer conversions I would use the `asZZ32`-style getters when I want a check, and `narrow`, `widen`, `signed`, `unsigned` or `big` when I want the low bits.
- In generic code over `T extends Number` I would call nothing on the `T`. I would expect `=` between a `ZZ64` and an `RR64` to answer `false` silently.
- I would not raise an integer base to a negative power.
- I would expect `/` on two integers to give a `QQ`, use `DIV` to truncate, and make an operand a float to get a float.

### Reductions and comprehensions (lines 112-116)

- Under walk I would not rely on a method's return type, a field, an assignment or a top-level variable to fix the type of `SUM`, `PROD`, `BIG MAX` or `BIG MIN`. Only a local variable's type or a top-level or local function's return type does (R-1008). The passage gives no remedy. I would guess at a written static argument, but the passage never shows its form.
- For my own reduction without an identity, I would extend `AssociativeReduction[\R\]` and declare `simpleJoin` at `R`, never at `Any` or untyped. I would not copy the team's tests.

### Implementation limits (lines 118-122)

- I would write every parameter type (R-405).
- Under walk I would write the lower bound of a strided subscript, for example `[0:3:2]`, rather than `[:3:2]` (R-609). That remedy is my inference.

## 2. Passages that would send a worker wrong, read two ways, or use a term the core does not give

1. **Lines 92 and 108: the type of a folded non-whole result that has radix points. Confidence: high.** Line 92 says "A quotient that is not whole stays `n / d` and defaults to `QQ`." The fold covers numerals with a radix point, so this reads as making `x = 1.0 / 3.0`, `x = 0.1 + 0.2` and `x = 0.5 * 1` into `QQ` values, not `RR64` values. It also leaves open whether `2.0 * 3.0` defaults to `ZZ32`. Line 108's remedy "For a fraction, write `2.0^(-1)`" has the same problem: it reads as giving a float, but by line 92 it folds to the `QQ` 1/2. A worker writing float constants in microGPT would assume `RR64` and meet coercion errors, or would read the text the other way and be wrong. The passage needs one example that states the type of `y = 1.0 / 8.0`.
2. **Line 3: which sentences count as decisions. Confidence: medium-high.** "A sentence that names a POSITIONS entry (P-N) states a decision ... A sentence without one states a fact of the tree." Most paragraphs open with a bolded sentence that cites P-N, followed by sentences that do not, for example lines 86-88 and lines 101-104. Read sentence by sentence, the derived examples such as `u: NN32 = 5` and `7 / 2` become facts that need a code or test citation. Read paragraph by paragraph, they inherit the decision. Uncited rules such as "`override` widens" (line 36) and "`/` on two integers answers a `QQ`" (line 110) are also called "rules" by line 7, yet "facts" by line 3.
3. **Line 7 against lines 47 and 96: P-180 against stated differences between the paths. Confidence: medium.** Line 7 says "Where the two paths differ, the difference is a defect". Line 96 says "Walk converts a value other than a numeral by its run-time type; the checker chooses statically", and line 47 says walk runs code without the `Index` bound. Neither is marked as a defect. A worker can read P-180 as covering every difference, and file these, or as covering only run-time results. The limit needs stating, for example that static checking is excluded until the switch-over.
4. **Line 47 against line 11: `Index` and the prelude. Confidence: medium.** Line 47 says to write `I extends Index` "in a generic of your own that runs under walk or is checked against the one library". Line 11 says the prelude lacks `Index`. A program that runs under walk and is also compiled without `FORTRESS_LIBRARY=one` would fail. The orientation never says which compile mode a worker should use by default. The core says only that `one` "fails at some constructs that walk runs".
5. **Line 17: the `Box[\T\]` example. Confidence: medium.** The reason given, "A value has at most one instance of a generic type", is the exclusion rule, but the passage does not name it. It also does not say that the shared `Box[\T\]` fixes `T`, so that `P[\T\]` and `Q[\T\]` are compared at one `T`. A reader can take the overloads as valid because of the `excludes` alone, and so miss that dropping `b` makes the pair invalid.
6. **Line 19: "wherever `self` stands". Confidence: medium.** This reads as either "`self` in different positions in two traits" or "the position of `self` is ignored when comparing". Neither reading says what counts as "equivalent parameter types" once `self` is replaced by its trait. One example is needed.
7. **Line 62: "each such declaration". Confidence: medium.** It follows "no declaration of the enclosing call applies as written", so "such" has no clear antecedent. Is it every declaration of the enclosing call, or each one that fails? And what happens if two give different expected types?
8. **Line 94: `-3` and the fold. Confidence: medium.** At a program's own type, `-3` is the prefix `-` applied to the numeral coercion's result. Line 92 says the fold covers "the arithmetic operators". It is unclear whether `-3` folds at a built-in type, for example whether `x: NN32 = -1` is a range refusal or a prefix `-` on `NN32`. It is also unclear whether `-3 + 1` at `Byte` needs the `ZZ32` coercion.
9. **Line 82: R-1064 is not marked "Silent defect". Confidence: medium.** Under walk, a tuple arm with an undefined name matches with no message, which fits line 9's definition of a silent defect. The checker's behaviour on such an arm is not given.
10. **Line 66-68: the syntax of conditional extension. Confidence: medium.** "an `extends` entry under a `where` clause" gives no syntax, and the core gives none. A worker cannot write or recognise the form without opening the specification.
11. **Line 114: no remedy for R-1008. Confidence: medium.** The passage says when walk and the checker sum in different types. It does not say what to write so that both agree, and does not show the form of a written static argument on `SUM`.
12. **Line 116: "join" collides with the core. Confidence: medium-low.** The core defines "the join" as the least common supertype. Here, `simpleJoin` and "fails at its first join" mean combining two results.
13. **Line 116: empty generator. Confidence: medium-low.** "`BIG MAX` over a generator still answers `R`" does not say what an empty generator gives: a raise or a value.
14. **Line 106: "as a `ZZ32` and a `ZZ64` or an `RR64`". Confidence: low-medium.** This groups two ways: "(`ZZ32`) and (`ZZ64` or `RR64`)", or "(`ZZ32` and `ZZ64`) or `RR64`". The first is meant, by line 96's exactness rule.
15. **Line 96: "only where the conversion is exact". Confidence: low-medium.** It can be read per value ("this `ZZ64` fits exactly") rather than per type. The `ZZ64` example settles it only for readers who connect the two.
16. **Line 5: limits of the "Not allowed" rule. Confidence: low-medium.** It can be read as allowing every other Working Draft example. But the papers win over the Working Draft (P-26), so an unmarked example can still break a later rule.
17. **Line 120: "the one api declaration". Confidence: low-medium.** It collides with the core's term "one library". It means "the single api declaration", but a reader can take it as an api of the one library.
18. **Line 41: "`...`" in a `comprises` clause. Confidence: low.** The core does not give this term.
19. **Line 36: "An `override` in a trait also overrides in every type below it". Confidence: low.** It is unclear what this adds to ordinary inheritance, or what action it should prompt.
20. **Lines 9 and 61: forward use of "row". Confidence: low.** Line 7 says "no row holds it" before line 9 defines a ledger row. Line 9's "write its test as for a row" does not say when the test is due: on meeting the defect, or as an `XXX` expected failure.
21. **Line 90 against line 88: defaults of the coercion's static arguments. Confidence: low.** "each converts as a numeral does where it stands ... and is a `ZZ` where nothing fixes a type" seems to contradict the numeral default `ZZ32` on line 88. It is reconcilable, but only if read slowly.

## 3. Repair history, or detail that changes no action and prevents no misunderstanding

The orientation has no repair history: no batch numbers, no "was fixed", no account of how a rule was found. The candidates for cutting are small:

- Line 84: "Both lie below `Numeral`, a sibling of the number types." A numeral type is valid only as the parameter type of a coercion or an operator (line 90), so where the numeral types sit in the hierarchy changes nothing a worker writes.
- Line 92: "`^` up to the exponent 4096". This bound changes an action only for a test that folds a huge power. It is rare enough to leave in the detail file.
- Line 54: "a function may be found unequal to another that behaves the same". No worker action follows. It prevents a misunderstanding only for someone who compares functions, which nothing here invites.
- Line 80: the two quoted error messages, 'Attempt to extend object type ZZ32' and 'Invalid type in extends clause: ZZ32'. They help recognise a failure but change no action. Keep them only if recognising failures by their message is meant to be part of the orientation. Line 82's 'Float is undefined.' does the same job.

Everything else either changes an action or blocks a likely assumption from Java, Scala or Haskell.
