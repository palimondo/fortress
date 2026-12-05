# Cold read of the climb-batch-37 orientation

Read: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md` (the core), and `explorations/compile-ladder/climb-batch-37/orientation/orientation.md`. Nothing else was opened. Line numbers below are the orientation's.

## 1. What I would do differently, by section

### Preamble (lines 1-7)

- I would sort each sentence by what it cites before acting on it. A P-N sentence is the curator's decision and may be cited as one. A sentence with no citation is built on but not cited as a decision. A sentence with a ledger row (I take `R-N` to be the row) or a FACTS entry (F-N) is unsettled. If the rules decide the case, I assert the rule's answer in an `XXX` test. If they do not, I assert today's behaviour in a plain test that cites the row.
- A sentence that opens "Until the switch-over" is a limit of the compiler's library. I would not fix it in the compiler's prelude.
- Before calling a disagreement a conflict, I would search FACTS and POSITIONS. I would question a rule only on new evidence. Where the papers and the specification's early text disagree, the papers win (P-26).
- I would distrust old notes, team tests and my training on three points: the number types do not nest, fixed-width arithmetic does not wrap, and walk converts arguments.
- Limits: the Working Draft is `Specification-1.0-frozen/`. Where a rule changed the specification, Appendix I keeps the original text.

### Dispatch and overloading (lines 9-24)

- Overloads may differ only in their static parameters (P-45). Overloading rules are applied to declared domains: the argument types accepted at some instance within the bounds. The more specific declaration's return type must fit at every instance the argument types allow, not just one.
- Exclusion is read over the whole tuple of parameter types (P-152). Where two declarations name the same generic type at a position, their static arguments are forced equal. If the pair needs a static parameter that those equalities leave free in order to exclude, both paths refuse it.
- When the checker tests whether two domains exclude each other, it puts the meet of a parameter's bounds in the parameter's place. It does this only where the parameter stands as a whole parameter type, a tuple element, or a member of an intersection or union. Inside a static argument the parameter stays as it is (P-157).
- Walk chooses by declared types, never by declaration order. A trait's generic method called with an argument outside its bound gives "Cannot unify".
- I would not change code just to pass walk's load check, nor take its acceptance as proof. I would look the case up first in `interpreter.md`, "What walk checks".
- Functional methods with equivalent parameter types are duplicates wherever `self` stands. Both paths refuse:
  - an abstract and a concrete method with the same types in one trait;
  - an object that inherits an abstract functional method from one trait and its body from another, unless the object redeclares it (P-149). Scala accepts this.
- When I give a program trait its own functional `+`, `-`, `MIN` or `MAX`, I would do one of these:
  - declare the trait `excludes { Number }`;
  - if the trait extends `Number`, declare it `excludes { HasRank }`;
  - put the operator in an object.

  Otherwise walk refuses the program at load ("fails the Meet Rule"). The checker accepts the overlap against the library's `+` (R-918), so a clean compile proves nothing here.

### Traits and objects (lines 26-64)

- **Exclusion rule.** The checker refuses a type that extends two instantiations of one generic trait. Walk runs such a type, but refuses overloads on two instantiations (R-416). I would not copy specification examples marked "Not allowed".
- **`comprises`.** It speaks of values. Several declarations that together cover a meet satisfy the Meet Rule. Walk checks extenders only against the main component's clauses (R-551).
- **`override` widens.** I would write `override` only when the new parameter types are strictly wider than the inherited ones. To replace a declaration at the same types, I would redeclare it without `override`. A Java-style `override` overrides nothing and is refused, both at load and statically, so one in the library stops every program. Limits:
  - the checker refuses the plain redeclaration where an object reaches a generic self-typed trait's method along two paths (R-1037);
  - the code generator refuses some forms with static parameters (R-1106).
- **Covering abstract methods.** An object covers an inherited abstract method with one body, or with narrower bodies that together cover it, with `comprises` read (P-147). Limits:
  - walk skips the check for a generic object (R-665);
  - the checker refuses a multi-body cover when static parameters are involved (R-725).
- **Self-typed traits.** A trait is self-typed if it has no `comprises` (or only `...`) and has a parameter bounded by itself, or by a self-typed trait that it extends.
  - In its bodies, `self` is `T[\X\]` intersected with `X`, so `self` returns without a cast.
  - An object must extend `T[\ItsOwnType\]`.
  - I would avoid a compiled `typecase` that gives `self` in one arm and another value in the other, because it fails JVM verification (R-1070).
  - When an object redeclares an abstract dotted method of such a trait, I would keep the same return type, because the checker refuses a narrower one (R-1094).
  - Walk wrongly refuses valid pairs in two cases: when the trait is self-typed only through another trait, and when the method has its own static parameters (R-999, R-1221).
- **`Index`.** I would write `I extends Index` in a generic over an indexed type (P-156). This conflicts with the compiled path today; see item 4 in part 2. Among the integer types only `ZZ32` is an `Index`. A tuple of `Index` types is an `Index`, so `m[i, j]` passes one index; `()` is not an `Index`. `Range` excludes `Index`. Departures: R-805 and R-806.
- **Ordering.** Pairs and triples are ordered only where every element type extends `StandardPartialOrder`. Walk refuses mixed number types at one position (R-1211). An `Unordered` comparison gives `false`, or `Unordered` from `CMP`. On lists:
  - the checker orders a list only where its element type extends `StandardTotalOrder`, so a list of `RR64` has no order (P-154);
  - walk orders every list (R-774).
- **Equality.** Where a type declares no `=`, `=` is `SEQV` (P-168). Consequences:
  - equal strings from two computations are not `SEQV`, but literals of one text are one object (P-171);
  - tuples of four or more elements fall back to `SEQV` (R-923).

  So I would give each value object its own `=` when it must compare by content. I would not confuse `≡` (on booleans) with `≣` (`SEQV`). Until the switch-over, the compiler's library has no `=` over `Any` or on tuples, and its `===` compares strings and the four fixed number types by `=` (R-908).

### Static parameters, `where` clauses and sizes (lines 66-85)

- **Unfixed parameters.** A parameter that a call leaves unfixed takes its bound, not `Nothing` (P-48). On the checker, that is the intersection of its upper bounds, narrowed by the expected type. Under walk:
  - a self-bounded parameter stays `OPEN`;
  - in an overload comparison, a compound type that holds `OPEN` admits only what it admits at `Bottom` (R-663);
  - three cases give `Bottom` (R-591, R-612, R-587).
- **Nested generic calls.** Under walk, I would write the static arguments of a generic call nested as an argument (`mk[\ZZ64\]()`): walk gives an argument no expected type (R-705, vs P-51).
- **`where` clauses.** I would use only the three built forms (P-151): conditional `extends`, a condition on static parameters, and a `where` variable in `comprises`. Any other `where` on an `extends` entry is silently made unconditional. Neither walk nor the compiled runtime enforces conditions (R-774, R-777), and the code generator emits nothing for a declaration's `where` clause. On the compiled path I would not call a function or method whose own `where` introduces a variable: such a call dies (R-867).
- **Sizes.** Sizes are equal when written alike after numeral arithmetic (P-55): `2 3` equals `6`, but `s0 s1` does not equal `s1 s0`. A static parameter is not known to differ from a numeral. Limits on size powers:
  - the checker refuses an exponent above 4096, except for bases 0, 1 and -1;
  - walk refuses a negative exponent;
  - the class loader throws a Java exception on a negative exponent (R-675).
- **Run-time sizes.** A size known only at run time comes from `reflect` in `NatReflect.fsi`. Such a call runs only under walk, and stays walk-only after the switch-over. On the compiled path, passing a value of a `comprises ... where` trait where a listed type is expected fails verification, including for a program's own trait (R-1173).

### Numbers (lines 87-116)

- **Own number types.** I would never extend a number type. I would declare a program's own number type below `Number` (P-160). I would recognise the two refusal messages, one per path. "The tower" in the record means these flat siblings.
- **Old type names.** For the team's names I would write `ZZ32`, `ZZ64`, `RR64`, `ZZ` and `NN64`. A catch-all `typecase` arm is written `x: Any =>`. In a tuple arm, an undefined name silently becomes a binder (R-1064).
- **Typed places.** A numeral converts where its place declares a type: a typed binding, an assignment, a field, a parameter or a return. It converts exactly into the integer types and `QQ`, and with one rounding into `RR64` and `RR32`. Out of range, or rounding to infinity, is refused: statically by the checker, at run time by walk. For an `RR64` infinity, I would use `import Constants.{infinity}`.
- **Untyped places.** Elsewhere a numeral takes its default: `ZZ32`, `ZZ64` or `ZZ` by size, and `RR64` with a radix point. The default sticks to the value: after `x = 0.1`, `q: QQ = x` is refused. A `nat` or `int` parameter used as a value is a `ZZ32`. At 2^31 or more it becomes a `ZZ64` under walk and an error on the compiled path (R-962).
- **Numeral types.** I would write a numeral type only as a coercion's or an operator's parameter type. For my own number type I would declare a generic numeral coercion, bounded with `where`. Points to know:
  - negative literals reach the type through its prefix `-`;
  - the coercion runs once per written place: at the place's first run under walk, at class load on the compiled path (P-176);
  - `array1` and `array2` give a `Vector` or a `Matrix` only at the eight library number types.
- **Folding.** An expression of numerals alone folds exactly before the checker (P-173). So `2147483647 + 1` is a `ZZ64`, and `0.1 + 0.2 = 0.3` is `true`. To test run-time arithmetic, I would use a typed variable operand. A folded constant reaches my own type only through a coercion from its default type, except for negation.
- **Conversion at calls.** Arguments convert by declared coercions at a call, a binding and an assignment. Walk picks the coercion by the run-time value (P-59). Walk does not convert:
  - at a declared return type (R-387);
  - a function argument between arrow types (R-1083), so I would declare the function at the parameter's arrow type.
- **Promotion.** A generic call is instantiated at the narrowest common coercion target (P-74), but walk takes the join for tuple and varargs elements. Where several declarations apply only by coercion, the call is "Ambiguous coercion", unless one of them takes the call's numerals at their default.
- **Numerals and specificity.** A numeral can select a more specific declaration that its coercion reaches (P-46): `k(5)` picks `k(x: NN32)` over `k(x: Any)`. Departures: R-1016 and R-1017.
- **Integer conversions.** The getters `asZZ32`, `asZZ64`, `asNN32`, `asNN64` and `asZZ` are checked. `narrow`, `widen`, `signed`, `unsigned` and `big` keep the low bits silently. `ZZ` has only `big`. The compiler's prelude has a smaller set (R-349).
- **`Number`.** I would not write generic code over `T extends Number` that calls number operations, because `Number` declares nothing. I would overload once per type instead. `=` across two number types works only where a coercion exists; otherwise it is `SEQV` and gives `false` silently. To compare across types I would use `x.asRR64`. The compiler's prelude has only `asRR64()`, on `ZZ32` and `NN32`.
- **Powers.** An integer `^` answers the base's type. At a negative exponent:
  - bases 1 and -1 give their power;
  - base 0 raises `DivisionByZero`;
  - any other base raises `IntegerOverflow`.

  For a fractional result, I would write `2.0^(-1)` or use a `QQ` base. The compiled library's limits are R-441 and R-523.
- **Division.** `/` on two integers gives a `QQ`. I would truncate with `DIV`, which rounds toward zero. For a float result, I would make one operand a float. No coercion carries `ZZ64` into `RR64`, so I would use `asRR64`. On the compiled path, `/` exists only at `RR64` until the switch-over.

### Reductions and comprehensions (lines 118-130)

- **Unwritten static argument.** For `SUM`, `PROD`, `BIG MAX` and `BIG MIN` the two paths take it from different places:
  - the checker takes the expected type;
  - walk takes the declared type of a local variable, or of a top-level or local function's return, and otherwise the join of the elements' run-time types.

  At a method's return, a field, a top-level variable or an assignment the two paths sum in different types (R-1008). I would write the static argument there. As a call's argument, a reduction sums in the body's type on both paths.
- **`BIG MIN_MAX`.** I would write both static arguments (R-1007). Walk's departures on empty and nested forms: R-716, R-717 and R-436.
- **My own reductions.** For a reduction without an identity, I would declare `simpleJoin` at `R`, never at `Any` or untyped. I would not copy the team's tests here.

### Implementation limits (lines 132-138)

- I would never write a `Maybe` as an `if` condition. Walk accepts one, but the checker does not.
- I would write every parameter type, unless the exported api gives it. A missing return type comes from the api, or else from the body.
- I would not use an implicit strided subscript `[:b:c]`, because walk picks the wrong elements (R-609). I would write the left end explicitly as `l:b:c`. The orientation implies this but never says it.

## 2. Passages that send a worker wrong, read two ways, or use a term the core does not give

1. **Line 7, "a ledger row".** Rows are cited only as `R-N`, and the file never says that `R-N` is a ledger row's id. The core says only "one row each". P-N and F-N are both introduced, so the gap stands out. A reader can infer it. *Confidence the gap is real: high. Harm: low to medium.* Fix: "(R-N)".

2. **Line 5 against bold rules phrased as facts about one path** (lines 28, 74, and also 15 and 134). Line 5 says each bold rule "states the rule of this tree". Line 74's bold rule says "**Only the checker** gives a call written as an argument the enclosing call's context (P-51)". That reads as if walk's behaviour is by design. Yet walk's behaviour then cites a ledger row (R-705). So a worker cannot tell whether to write an `XXX` test (walk should give context) or a plain test. Line 28 has the same problem in weaker form: "**The compiled checker applies the exclusion rule**". The core states the rule for all types ("No type may extend two instantiations"), so walk running such a type (R-416) is presumably a departure, but the bold names only the checker. *Confidence: medium-high for line 74, medium for line 28.*

3. **Line 7, the `XXX`-or-plain-test decision.** This depends on whether "the rules decide the case", but most row-cited sentences do not say. Some are labelled ("In a departure", "Two departures", "Departures under walk"). Others are not: R-551, R-663, R-665, R-705, R-774, R-777, R-867, R-962, R-1064, R-1070, R-1173, R-609. Some sentences also state what look like gaps but cite no row and no P-N. In line 81: "The checker reads an `extends` entry with any other `where` clause as unconditional, without a message" and "The code generator ... emits no code for it". A worker cannot tell whether these are known (record them) or new (explore). *Confidence: medium.*

4. **Line 48, `Index` against "Until the switch-over".** The line says: "In the library, and in your own generic over such a type that runs under walk or is checked against the interpreter's library, write `I extends Index`." It then says: "Until the switch-over, the compiler's prelude declares no `Index`, so a program that names it does not compile." So a test meant to run on walk and on today's compiled path cannot follow the instruction. Walk runs the code without the bound, so the answer is probably "omit the bound for a program on both paths today". The file never says so. *Confidence that it sends a worker wrong: medium-high.*

5. **Line 91, the tuple-arm binder.** It reads as self-contradictory. The line says "an undefined name is read as a binder that takes any element, on both paths", but then "Compiled, with an `Any` selector, the checker refuses that arm: '... is unreachable.'" A reader cannot see why a binder that takes anything makes the arm unreachable, or whether "on both paths" covers the checker. *Confidence: medium.*

6. **Line 68, `OPEN`.** The line says "Every value passes `OPEN` itself", then "a type that holds `OPEN` admits only what it admits at `Bottom`". It reads two ways: does `OPEN` standing alone "hold `OPEN`"? The example implies that only compound types such as `(T,T)` do, but this is not stated. *Confidence: medium-low.*

7. **Line 32, "self-typed".** The term is used ("a generic self-typed trait") four paragraphs before line 36 defines it, and the core does not give it. Also, R-1037 refuses exactly the fix that the paragraph prescribes (redeclare without `override`), and no alternative is given beyond a pointer. *Confidence: medium-low.*

8. **Lines 43-46, "the valid pair".** "In two cases walk does not read `self` so, and its load check refuses the valid pair" can be read two ways. The pair could be the library's `+` and `-` beside `AdditiveGroup`'s, which would mean the library fails to load. Or it could be a program's analogous pair. Only the second makes sense, but the wording points to the first. *Confidence: medium-low.*

9. **Line 41, "a `typecase` with `self` in one arm and another value in the other".** It is unclear whether `self` is the arm's result or something tested in the arm. *Confidence: low-medium.*

10. **Line 99, "So `Byte`'s body is `Byte(v)`".** This means the coercion's body, but `Byte`'s body is the object's body, which declares the coercion. *Confidence: low-medium.*

11. **Line 122, "A reduction whose bound does not name its parameter takes its bound, or the expected type where the bound does not fit."** "Fit" what: the expected type, or the body? *Confidence: low-medium.*

12. **Lines 7, 110, 112, 114 and 116, "compiler's library" against "compiler's prelude".** The "Until the switch-over" sentences alternate between the two terms. The core says the prelude is "three files of its library". It is unclear whether a limit stated of "the compiler's library" (lines 64, 114) lives in the prelude, and whether "do not fix it in the compiler's prelude" covers the library's other files. *Confidence: low-medium.*

13. **Line 7, rows inside "Until the switch-over" sentences** (R-908, R-349, R-441, R-523). Two instructions meet here: a row asks for a test (`XXX` or plain), and "Until the switch-over" says not to fix it. The file does not say whether to write tests against a library that will be deleted. *Confidence: low-medium.*

14. **Line 48, "the count stage".** The core names it once (as a total of 0 for `FortressLibrary`) and defines it nowhere. Nothing here says whether it is a stage of the gate or something else. *Confidence: low-medium.*

15. **Line 30 against the core.** The core says two overloads are accepted if "a third covers their meet", which reads as one declaration. Line 30 says "several declarations that together cover the meet serve". The orientation is presumably right (P-60), but the core contradicts it as written. *Confidence: low-medium.*

16. **Line 116, "No coercion carries a `ZZ64` into `RR64`", against the core.** The core says "A wider type declares a `coerce` from each narrower one" and never defines "wider". A reader will take `RR64` to be wider than `ZZ64` and expect the coercion. The orientation never ties its exception to the core's sentence. *Confidence: low-medium.*

17. **Line 101, "under walk `lr = 1/1000` is a `QQ`".** The compiled result is unstated: presumably a static error, given line 116. For the model program a learning rate written this way is a slow exact rational, and the action (`lr: RR64 = 1/1000`, or `0.001`) is not given. *Confidence: medium-low.*

18. **Line 138, the strided subscript.** The bold limits this to walk ("under walk"), but the cause given is the library's completion of `:b:c`. Since the compiled path moves onto that library at the switch-over, the defect will presumably reach compiled programs too. Neither the compiled behaviour nor the workaround is stated. *Confidence: low-medium.*

19. **Line 81, "checked at a call".** It is unclear whether this means statically at the call site or at run time. The next sentences ("the compiled runtime does not check it") suggest run time, which leaves the rule's meaning open. *Confidence: low-medium.*

20. **Line 95, "exactly into the five integer types".** It does not say whether `n: ZZ32 = 2.0` (exact value 2) binds and `2.5` is refused. *Confidence: low.*

21. **Line 24, the example `h(self): ZZ32` in trait `S` beside `h(x: String)`.** The example holds only if `String` is a trait. The same paragraph says that an object excludes every trait it does not extend, and line 61 calls a string a reference object. A reader may conclude that `S` and `String` already exclude each other. *Confidence: low.*

22. **Terms the core does not give.**
    - "meet" (lines 13 and 24): the core gives "join" but not its dual.
    - "extenders" (line 30).
    - "`XXX` prefix" (line 7): a prefix of what? The core says only "`XXX` expected failures".
    - "size power" (line 83).

    *Confidence: low; each is inferable.*

23. **Line 5, two homes for the team's text.** It names `Specification-1.0-frozen/` (the Working Draft) and Appendix I. When citing the team's original wording, which one to use is not said. *Confidence: low.*

24. **Line 3, "This part".** The file calls itself a part and carries `references/revival-changes.md`'s description. Its cross-references (`interpreter.md`, `compiler.md`, `exploring.md`) omit `references/`, while the core always writes `references/x.md`. If this becomes the orientation, a reader of the orientation alone needs those paths. *Confidence: low.*

25. **Line 7, "fixed-width arithmetic does not wrap".** Line 101 mentions "the wrapping, saturating and bitwise operators", and the core points to `library.md` for "wrapping". The preamble's phrase is right for the ordinary operators only. *Confidence: low.*

26. **Lines 55-64, placement.** Ordering and `=`/`SEQV` sit under "Traits and objects". A worker looking for equality of numbers looks under "Numbers", which points back. *Confidence: low; a navigation cost, not a wrong turn.*

## 3. Repair history, or detail that changes no action and prevents no misunderstanding

- **Line 7, the F-N sentence.** "A departure that cites a FACTS entry (F-N) in place of a row is known too..." No sentence in this file cites an F-N entry, so it changes no action here. Keep it only if the orientation is meant to govern other parts too. *Confidence: medium.*
- **Line 43, the justification.** "With the reading of the exclusion test and the bounds that the test reads, the library's generic `+` and `-` ... are valid beside `AdditiveGroup`'s own. Walk reads `self` in the same way, so it loads such a pair..." This justifies the library's current state and reads like the record of a past fix. Its one use is to stop a worker "fixing" that pair, which one clause could say. *Confidence: medium.*
- **Line 32, "The code generator refuses some forms where static parameters take part (`compiler.md`, R-1106)."** No form is given, so it changes no action without the other file. Either state the form or drop it to a pointer. *Confidence: medium.*
- **Line 134, "Walk will run the checker only after the switch-over (P-12)."** A future plan that changes nothing a worker does today. *Confidence: low-medium.*
- **Line 83, edge detail.** The size-power limits (4096; bases 0, 1, -1) and the class loader's Java exception on a negative exponent (R-675) rarely change an action in this orientation. They belong in `compiler.md`. *Confidence: low.*
- **Line 130, "lifts its elements to `Maybe[\R\]` inside the reduction".** The action is "declare `simpleJoin` at `R`", and the internal `Maybe` lifting adds nothing to it. If anything, it invites the wrong `simpleJoin` signature. *Confidence: low.*
- **Lines 93 and 89, small asides.** "The compiler's prelude follows the same design (P-37)" and "its values are the value object `Ratio` (P-166)" change little for a worker. *Confidence: low.*
- **Lines 110, 112, 114 and 116, the compiler's-prelude inventories.** These lists (which getters, which powers, `asRR64()` with parentheses) do change action for a compiled test written today. But they are long, they end at the switch-over, and they would fit `compiler.md` better than an orientation that every worker reads. *Confidence: low; not wrong, only heavy.*

I found no passage written as dated repair history ("was", "used to", "fixed in"). The file is clean of that.
