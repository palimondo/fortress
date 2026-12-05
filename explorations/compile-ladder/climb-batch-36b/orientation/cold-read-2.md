# Cold read 2 of the orientation

Read: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md` (the core), and `explorations/compile-ladder/climb-batch-36b/orientation/orientation.md`, and nothing else. Line numbers are those of `orientation.md` as read.

## 1. What I would do differently, section by section

### Opening (lines 1-7)

- I would sort every sentence I lean on by its marker. A bold sentence is the tree's rule. A sentence with P-N is a decision of the curator that I may cite as one. A sentence with no marker is one I build on but do not cite as a decision. A sentence with a ledger row is unsettled.
- For a behaviour that cites a ledger row, I would test it in one of two ways. Where the rules decide the case, I would write an `XXX` test that asserts the rule's answer. Where they do not, I would write a plain test that asserts today's behaviour and cites the row.
- A sentence that opens "Until the switch-over" names a limit that I would leave alone. I would not fix it in the compiler's prelude.
- Before I call a disagreement a conflict, I would search FACTS and POSITIONS. I would question a rule only on new evidence.
- When the papers and the specification's early text disagree, I would expect the papers to win (P-26).
- I would not trust old notes, team tests or my training on three points: whether the number types nest, whether fixed-width arithmetic wraps, and whether walk converts arguments.
- Limits: the opening does not say how to test a bold sentence that states a split between the paths (see 2.2). It gives no guidance for a row-citing sentence that is also a prelude limit (see 2.3).

### Dispatch and overloading (lines 9-24)

- I would allow overloads that differ only in their static-parameter bounds (P-45). I would check the Return Type Rule at every instance that the arguments allow, not at one.
- I would read exclusion over the whole tuple of parameter types (P-152). Two uses of one generic type at a position force their static arguments to be equal. A pair whose exclusion needs a parameter that those equalities leave free is refused on both paths.
- In the checker's exclusion test, a parameter that stands bare is replaced by the meet of its bounds. "Bare" means a whole parameter type, a tuple element, or a member of a union or intersection. Inside a static argument the parameter stays as it is (P-157).
- I would not expect declaration order to matter under walk.
- I would not take walk's load check as the verdict, either way. Before I changed code to pass it, I would look up the case in `interpreter.md`, "What walk checks".
- Functional methods that differ only in where `self` stands are duplicates. I would not declare both.
- In one trait, I would not declare an abstract and a concrete method at the same types.
- An object may inherit an abstract functional method from one trait and its body from another. I would make it redeclare the method itself (P-149), unlike in Scala.
- A program trait that declares its own functional `+`, `-`, `MIN` or `MAX` needs one of three fixes: `excludes { Number }`, or `excludes { HasRank }` if the trait extends `Number`, or putting the operator on an object. I would not trust the checker to catch the clash with the library: it does not across components (R-918). Walk does catch it, at load: "fails the Meet Rule".

### Traits and objects (lines 26-64)

- I would never let a type extend two instantiations of one generic trait (P-43, P-97). Walk running such a type proves nothing. I would not copy the specification's examples marked "Not allowed".
- I would read `comprises` as a statement about values. Several declarations can together cover a meet.
- I would use `override` only to widen the parameter types. To replace an inherited declaration at the same types, I would redeclare it without `override`. A Java-style `override` stops every program under walk.
- An object can cover an inherited abstract method with one body, or with several narrower bodies (P-147). Where static parameters take part, I would use one body (R-725).
- I would make each object that extends a self-typed `T[\A\]` an `A` itself.
- In a compiled `typecase`, `self` in one arm and another value in the other fails verification when the class loads (R-1070). I would bind `self` there through `do r: X = self; r end`.
- Before compiled code relies on a body of `T` calling a method on an `X`, I would write a compiled test of it (R-1052).
- An object that redeclares an abstract dotted method of `T` would keep `T`'s return type, with the object's type in place of `X`. A getter pair also works (R-1094).
- In a generic over an indexed type that is checked against the interpreter's library, I would write `I extends Index` (P-156). The compiler's prelude has no `Index` yet.
- Only `ZZ32` extends `Index`, and a tuple of `Index` types is an `Index`. I would not overload on `Index` against a tuple of `Index` types.
- I would compare pairs and triples only where every element type extends `StandardPartialOrder`. In the checker, I would compare lists only where the element type extends `StandardTotalOrder[\E\]` (P-154).
- Equality: where a type declares no `=`, `=` is `SEQV` (P-168). So I would give a value object its own `=`, or compare its parts, whenever strings or other reference objects are inside it.
- A tuple of four or more elements has no `=`, so it falls back to `SEQV` (R-923).
- I would use `EQV`/`≡` only on booleans.
- Two string literals of one text are one object (P-171), so equal literals pass `SEQV`.
- Until the switch-over, the compiler's library has no `=` over `Any` and none on tuples. Its `===` compares strings and the four fixed numeric types by `=` (R-908).

### Static parameters, `where` clauses and sizes (lines 66-85)

- I would expect a type parameter that no call fixes to take its bound, not `Nothing` (P-48). The exception is under walk: a self-bounded parameter stays `OPEN`, and the three listed shapes give `Bottom` (R-591, R-612, R-587).
- Under walk, I would write the static arguments of a call that sits in an argument position, as `mk[\ZZ64\]()` (R-705).
- I would use only the three built `where` forms (P-151). Any other `where` on an `extends` entry is silently made unconditional.
- I would not count on a run-time check of a `where` condition: walk runs dotted calls that break one (R-777), and the compiled runtime does not check them.
- In compiled code, I would avoid calling a function whose own clause introduces a variable such as `where [\nat n\]` (R-867).
- I would treat sizes as equal only when they are written alike after numeral arithmetic (P-55), so `s0 s1` is not `s1 s0`. I would keep size exponents at 4096 or less, and never negative.
- I would use `reflect`/`NatParam` only under walk, also after the switch-over. Passing a value of a trait whose `comprises` lists a type at a `where`-clause size fails verification in compiled code (R-1173). This holds for my own traits too.

### Numbers (lines 87-116)

- I would write `ZZ32`, `ZZ64`, `RR64`, `ZZ` and `NN64`, never `Int`, `Long`, `Float`, `BigNum` or `UnsignedLong`. The catch-all `typecase` arm is `x: Any =>`.
- I would never extend a number type. My own number type goes below `Number` (P-160).
- A numeral takes the type of the place it stands in: a typed binding, an assignment, a field, a parameter or a declared return type (P-173). Elsewhere it takes its default (`ZZ32`/`ZZ64`/`ZZ`, or `RR64` with a radix point), and that default stays the value's type.
- I would expect a `nat` or `int` parameter used as a value to be a `ZZ32`.
- For my own number type, I would declare a numeral coercion that is generic over the numeral's numbers and bounded by a `where` clause.
- I would add a prefix `-` to that type if it must take negative constants, and a `coerce(q: QQ)` if it must take folded quotients.
- I would expect the coercion to run once per place in the source.
- In a test of run-time arithmetic or concatenation, I would make one operand a variable, because expressions of numerals alone fold before the checker.
- To convert between integer types, I would use the checked getters (`asZZ32` and the others) or the low-bits functions (`narrow`, `widen`, `signed`, `unsigned`, `big`). `ZZ` has only `big` (P-161).
- I would write no generic arithmetic over `T extends Number` (P-165). I would declare one function for each number type instead.
- `=` across two number types is false, with no error, unless a coercion connects them. For a cross-type comparison I would convert first, as `x.asRR64 = y`.
- `^` answers in its base's type, and an integer base raises at a negative exponent. For a fraction, I would use a float or `QQ` base (P-153).
- `/` on two integers gives a `QQ`. I would use `DIV` to truncate. I would convert a `ZZ64` with `asRR64`, because no coercion carries it into `RR64`.
- Until the switch-over, the compiled path lacks `QQ` and `Index`, has only some getters and only `RR64` `/`, and its `asRR64()` takes parentheses and exists on `ZZ32` and `NN32` only.

### Reductions and comprehensions (lines 118-130)

- I would write the static argument of `SUM`, `PROD`, `BIG MAX` and `BIG MIN` wherever the value lands in a method's return, a field, a top-level variable or an assignment. In those places the two paths sum in different types (R-1008).
- I would always write both static arguments of `BIG MIN_MAX` (R-1007).
- I would not rely on an empty `SUM`'s type under walk (R-716, R-436).
- In a reduction that I write, I would type `simpleJoin` at `R`, never at `Any` and never untyped. I would not copy the team's tests that do.

### Implementation limits (lines 132-136)

- I would never write a `Maybe` as an `if` condition.
- I would write every parameter type, even where the api gives it, because walk departs in implementing methods (R-405). A function's return type may come from the api.

## 2. Passages that would send a worker wrong, read two ways, or use a term the core does not give

1. **"R-N" is never defined (lines 7 onward).** The opening defines P-N (POSITIONS) and F-N (FACTS), and it says that a sentence citing "a ledger row" is unsettled. It never says that `R-416` and its kind are ledger rows. The whole testing rule of line 7 depends on recognising them. A worker will probably guess right. Confidence that it should be stated: medium.

2. **The bold sentence at line 122 states a split between the paths as the rule of the tree.** The opening says that "Each bold rule states the rule of this tree". Line 122's bold sentence says that the two paths fix the reduction's static argument "from different places", and line 124 then cites R-1008 for the same split. So a worker cannot tell which answer the rule gives, or what to assert in an `XXX` test: the checker's expected type, or walk's declared type of the value. Line 17 ("Walk's load check is not the verdict…") and line 134 ("Walk has no static types.") are also bold without being rules, but they do no harm. Confidence: medium-high.

3. **Some row-citing sentences are compiler-prelude limits that do not open with "Until the switch-over".** These are line 64 (R-908), line 110 ("It has no `big`…", R-349) and line 114 ("Its `ZZ32` power gives 0…", R-441, R-523). Line 7 gives two incompatible handlings. A row means writing a test, possibly an `XXX` one. A prelude limit means leaving it alone. A worker could write an `XXX` test against the compiler's library, or try to fix it. Confidence: medium.

4. **"Only the checker gives a call written as an argument the enclosing call's context (P-51)" (line 74), and then R-705 for walk not doing so.** Read as a rule, "only the checker" makes walk's behaviour correct. The ledger row makes it a departure. The answer decides between a plain test and an `XXX` test. Confidence: medium.

5. **`OPEN` (line 68).** "Every value passes `OPEN` itself" seems to contradict "a type that holds `OPEN` admits only what it admits at `Bottom`". The passage does not say whether a bare `x: T`, with `T` open, counts as "a type that holds `OPEN`" when walk compares overloads. If it does, `pick(x: T)` would admit nothing in that comparison. Confidence: medium.

6. **The tuple arm of `typecase` (line 91).** The passage says that an undefined name in a tuple arm "is read as a binder that takes any element, on both paths". It then says that, compiled with an `Any` selector, "the checker refuses that arm: … is unreachable". A binder that takes anything cannot be unreachable, so one of the two statements is wrong or incomplete. Confidence: medium.

7. **`Index` on both paths today (line 48).** The passage says to write `I extends Index` in "your own generic … that runs under walk or is checked against the interpreter's library". It also says that, until the switch-over, a program that names `Index` "does not compile". A worker writing a test meant to run under walk and also compile today against the compiler's prelude gets no answer. Should they leave out the bound, which walk accepts? Or compile only with `FORTRESS_LIBRARY=one`? Confidence: medium.

8. **The cause given for "a compiled `7 / 2` is a static error" (line 116).** The passage blames the prelude for declaring `/` only at `RR64`. But by line 101, `7 / 2` consists of numerals alone, so it folds before the checker into a `QQ` constant, which the prelude lacks. So the stated cause does not fit the example. A worker who tests compiled integer `/` with numerals tests the fold, not `/`. Confidence: medium-low.

9. **"The checker checks that an overriding return type is a subtype" (line 32).** The passage does not say a subtype of what. Under "`override` widens", the inherited declaration is the more specific one. The core's Return Type Rule makes the more specific declaration's return type the subtype, which is the reverse of Java's covariant reading that this sentence suggests. Confidence: medium-low.

10. **"For a generic object that lists `T` first in its `extends` clause, no test covers such a body (R-1052)" (line 41).** It is unclear whether this is known to fail or only untested. It is also unclear whether the position of `T` in the `extends` clause matters, and what holds when `T` is not listed first. Confidence: medium-low.

11. **"such a pair" and "the valid pair" (line 43).** The antecedent is unclear. It could be the library's array-and-number `+` beside `AdditiveGroup`'s, or any overload pair whose exclusion needs `self` read as the intersection. The two cases in lines 45-46 depend on that reading. Confidence: medium-low.

12. **"A reduction whose bound does not name its parameter takes its bound, or the expected type where the bound does not fit" (line 122).** "Does not fit" is unclear: it could mean that the bound does not fit the expected type, or the reverse. Confidence: low-medium.

13. **"compiler's library" and "compiler's prelude" are used interchangeably** (lines 7, 48, 64, 89, 110, 112, 114 and 116). The core calls the prelude "three files of its library", so a reader may ask whether the limits stated for the "library" lie outside the three files that are deleted at the switch-over. Line 116 likewise says "the one library" once, where every other line says "the interpreter's library". The core makes the two the same, but the switch of name invites a second reading. Confidence: low.

14. **"A numeral at a parameter of type `Index` takes its default, a `ZZ32`" (line 50).** By line 97, the default is `ZZ64` or `ZZ` for a numeral that does not fit `ZZ32`, and neither is an `Index`. Confidence: low.

15. **Places that convert (lines 95 and 103).** For numerals, the places are a typed binding, an assignment, a field, a parameter and a declared return type. For other values under walk, the list is a call, a typed binding and an assignment, and it omits fields. The passage does not say whether walk converts a non-numeral at a field. Confidence: low.

16. **The `String` example (line 24).** "Nothing covers the meet of `S` and `String`" relies on `String` being a trait without `comprises`. The same paragraph says that an object excludes every trait that it does not extend, and the core calls a string a reference object. A reader may conclude that `S` and `String` exclude each other. Confidence: low.

17. **Pairs and triples (line 55).** The passage gives only walk's refusal of element types that do not extend `StandardPartialOrder`, and it does not say what the checker does. `Unordered` is not defined (it is presumably a `CMP` result). Confidence: low.

18. **`BIG MAX` (line 130).** "Lifts its elements to `Maybe[\R\]`" sits beside "`simpleJoin` takes and answers `R`". A skimmer may declare `simpleJoin` over `Maybe`. The passage also does not say what `BIG MAX` over an empty generator gives. Confidence: low.

19. **Terms that the core does not give, or gives only in passing:**
   - "count stage" (line 48): the core mentions it but does not define it.
   - "self-typed": used at line 32, before line 36 defines it.
   - "Meet Rule": the name is introduced at line 24, while the core states the rule without naming it. This is adequate.
   - `StandardPartialOrder`, `StandardTotalOrder`, `Unordered`, `__bigOperator`, `NatParam` and `Constants`: library names. Workers can follow them.
   - "Working Draft", "declared domain", "clause form", `OPEN` and "plain test" are defined where they first appear.

   Confidence that any of these misleads: low.

20. **Placement.** Equality and `SEQV` (lines 57-64), `Index` (lines 48-53) and tuple ordering (line 55) sit under "Traits and objects". A worker who looks for the rule of `=` under "Numbers" finds only cross-references back. Confidence: low (organisation, not error).

## 3. Repair history, or detail that changes no action and prevents no misunderstanding

1. **Line 7: "A departure that cites a FACTS entry (F-N) in place of a row is known too: test it as one that cites a row, and cite the entry."** No sentence in the file cites an F-N, so this rule has nothing to apply to here. Cut it, unless the file is to gain F-N citations. Confidence: medium.

2. **Line 41: "runs, also from an arm of a conditional or a `case` expression, a function expression or a local function".** This lists the forms that now work, one by one, and reads as a record of fixes. The action is the same with or without the list: the body runs, except in the one `typecase` shape. Confidence: medium.

3. **Line 43: "With the reading of the exclusion test … the library's generic `+` and `-` between an array and a number are valid beside `AdditiveGroup`'s own. Walk reads `self` in the same way, so it loads such a pair in the library and in a program's own component."** This justifies why the library is valid. It changes no action for a worker. It might stop someone reviewing the library from "fixing" it, but it also creates the unclear "such a pair" (2.11). Confidence: low-medium.

4. **Line 93: "The compiler's prelude follows the same design (P-37)."** It changes no action for a program, and the prelude's limits are listed elsewhere. Confidence: low.

5. **Line 114: "Its `ZZ32` power gives 0 at a negative exponent for other bases. At a base of 0 it throws a Java exception that no `catch` sees (R-441, R-523)."** This is a prelude behaviour that ends at the switch-over and is not to be fixed. It helps only to recognise a failure, and it causes the ambiguity in 2.3. Confidence: low.

6. **Line 64: "A float numeral converts where `RR64` is declared ("Numbers"), so `y: RR64 = 0.5` is `SEQV` a computed `RR64` 0.5."** This follows from the rules in "Numbers" and changes no action here. Confidence: low.

7. **Line 130: "lifts its elements to `Maybe[\R\]` inside the reduction."** This is mechanism. The action is "type `simpleJoin` at `R`", and the Maybe detail invites the misreading in 2.18. Confidence: low.

These pass both questions and should stay:
- the error-message strings on lines 89, 91 and 95, which let a worker recognise a refusal;
- "The record calls the number types 'the tower'", which a worker needs to read the record;
- the contrasts with Scala and Java on lines 22 and 30;
- "Walk will run the checker only after the switch-over (P-12)".
