# Cold read 2: the orientation of climb-batch-37

Read: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md` (the core), and
`explorations/compile-ladder/climb-batch-37/orientation/orientation.md`
(139 lines). I opened nothing else. Line numbers are the orientation's.

## 1. What I would do differently, by section

### Opening (lines 1-7)

- I would take each bold sentence as this tree's rule over the specification,
  the Working Draft (`Specification-1.0-frozen/`), the team's tests and my
  training. Where the specification's early text and the later papers
  disagree, I would expect the rule to follow the papers.
- I would cite a sentence that names P-N as a curator decision. I would build
  on an untagged sentence, but not cite it as a decision.
- For a sentence that cites R-N (or F-N), I would write an `XXX` test that
  asserts the rule's answer where the rules decide the case. Where they do
  not, I would write a plain test of today's behaviour that cites the row.
- I would not fix a limit stated as "Until the switch-over" in the compiler's
  prelude.
- Before calling a disagreement a conflict, I would search FACTS and
  POSITIONS. I would not trust an old note, a team test or my own training on
  number nesting, wrapping, or walk's argument conversion.
- Limits: the choice of test needs the rule's answer, and several R-sentences
  leave it out (2.4). The section does not say what to cite for an untagged
  rule (2.6).

### Dispatch and overloading (9-24)

- Overloads may differ only in their static parameters (P-45). The checker
  judges them by declared domains, and the Return Type Rule must hold at
  every instance, not at one.
- For two generic overloads to exclude each other, I would tie every static
  parameter that the exclusion needs to the other declaration, through a
  generic type that both name at one position (P-152). In its exclusion test,
  the checker puts the meet of the bounds in place of a whole-type parameter
  (P-157).
- I would never rely on the order of declarations. I would read
  "Cannot unify" as a call of a trait's generic method with an argument
  outside a bound.
- I would take neither walk's acceptance nor its refusal at load as the
  verdict. First I would look the case up in `interpreter.md`,
  "What walk checks".
- Two functional methods with equivalent parameter types are duplicates,
  whichever position `self` takes, and an abstract declaration counts. If an
  object inherits an abstract method from one trait and its body from
  another, I would redeclare the method in the object (P-149). Scala accepts
  this pattern; Fortress refuses it.
- If a program's trait declares its own functional `+`, `-`, `MIN` or `MAX`,
  I would add `excludes { Number }` to the trait, or `excludes { HasRank }`
  if the trait extends `Number`. Otherwise I would move the operator into an
  object. Without one of these, walk refuses at load with "fails the Meet
  Rule". The checker accepts the pair against the library (R-918), and I
  would not trust that.
- An abstract functional method takes part in the Meet Rule. So `h(self)` in
  trait `S`, beside a top-level `h(x: String)`, needs either an exclusion or
  a cover.
- Limits: P-157 and the duplicate rule are stated for the checker only, and
  walk's behaviour in those cases is not given.

### Traits and objects (26-64)

- No type may extend two instantiations of one generic trait. The checker
  refuses one; walk runs it (R-416). Under walk, I would not overload on two
  instantiations such as `Tg[\3\]` and `Tg[\4\]`. I would not copy the
  examples marked "Not allowed".
- A `comprises` clause speaks of values. Several declarations that together
  cover a meet satisfy the Meet Rule. Walk checks extenders only against the
  main component's clauses (R-551).
- I would write `override` only where my parameter types are strictly wider
  than the inherited ones. To replace a declaration at the same types, I
  would redeclare it without `override`. Above all, I would never put a
  Java-style `override` in the library: under walk it stops every program.
- An object meets an inherited abstract method through bodies that cover its
  parameter types. Where static parameters take part, I would give one body
  at the abstract's own types (R-725). Walk does not check a generic object
  (R-665).
- A trait is self-typed if it has no `comprises` clause (or only `...`) and a
  parameter bounded by the trait itself, directly or through a self-typed
  parent.
  - In its bodies, `self` is the intersection `T[\X\]` and `X`.
  - I would extend `T[\A\]` only from an `A`.
  - In compiled code, I would avoid a `typecase` that gives `self` in one arm
    and another value in the other (R-1070).
  - Where an object redeclares an abstract dotted method of `T`, I would keep
    the same return type on the compiled path (R-1094).
  - I would expect walk to refuse a valid pair in the two cases of R-999 and
    R-1221.
- For indexing:
  - In generic code over an indexed type, for walk or the one library, I
    would write `I extends Index`. The compiler's prelude has no `Index`.
  - Only `ZZ32` is an `Index`, so I would convert a `ZZ64` index with
    `asZZ32`.
  - A tuple of `Index` types is an `Index`. `f(Index)` and `f((Index, Index))`
    do not exclude each other.
  - On the compiled path, I would pass a tuple at a parameter of type `I`,
    not of type `Index` (R-805).
- I would compare pairs and triples only where each element type extends
  `StandardPartialOrder`. Under walk, I would not mix number types at one
  position (R-1211). For the checker, a list of `RR64` has no `<` (P-154).
- A type without its own `=` compares by `SEQV`. So a value object that holds
  computed strings is not `=` to an equal one: I would give it an `=`, or
  compare its parts.
  - Tuples longer than three fall back to `SEQV` (R-923).
  - I would never use `EQV`/`≡` except on booleans.
  - Two string literals with the same text are one object.
- Limits: see 2.7, 2.12, 2.15 and 2.20.

### Static parameters, where clauses and sizes (66-85)

- A type parameter that a call does not fix takes its bound, not `Nothing`
  (P-48). Under walk, I would write the static arguments in three places:
  where a bound names the parameter itself (`OPEN`), in the three cases that
  give `Bottom` (R-591, R-612, R-587), and for a call written as an argument,
  such as `mk[\ZZ64\]()` (P-51, R-705).
- Only three forms of `where` are built. I would not count on the run time to
  check a conditional extension or a method's own condition (R-774, R-777,
  generated code). In compiled code, I would avoid a function whose own
  clause introduces a variable, such as `where [\nat n\]` (R-867).
- Sizes are equal only when written alike after numeral arithmetic, so
  `s0 s1` is not `s1 s0`. A size power must keep its exponent at or below
  4096.
- I would read a size known only at run time with `reflect`, and only under
  walk, which stays so after the switch-over. In compiled code, I would not
  pass a value of a `NatParam`-like trait where a listed type is expected
  (R-1173).

### Numbers (87-116)

- I would replace the team's `Int`, `Long`, `Float`, `BigNum` and
  `UnsignedLong` with `ZZ32`, `ZZ64`, `RR64`, `ZZ` and `NN64`. A `typecase`
  arm over every value is `x: Any =>`, never `x =>`.
- I would never extend a number type. A program's own number type goes below
  `Number`, with a numeral coercion generic over `[\nat n, nat r, nat v\]` and
  a `where` clause that bounds it. Writing `-3` for it needs the type's prefix
  `-`.
- A numeral converts at a typed place and otherwise takes its default. After
  `x = 0.1`, `x` stays an `RR64`. To get a `QQ` or an `NN32`, I would write
  the type at the binding.
- An expression of numerals alone folds exactly. To test overflow or
  concatenation at run time, I would use a typed variable operand. Under
  walk, `lr = 1/1000` is a `QQ`, so I would write `lr: RR64 = 1/1000` (my
  inference).
- To convert between integer types, I would use a checked getter, `asZZ32`
  and the rest. A low-bits function (`narrow`, `widen`, `signed`, `unsigned`,
  `big`) wraps instead. A `ZZ` has only `big`.
- `Number` declares nothing, so I would write no numeric generic over
  `T extends Number`: I would declare one function for each number type.
  Where no coercion carries one type into the other, as from `ZZ64` to
  `RR64`, `=` across them is silently `false`. I would compare with
  `.asRR64`.
- `/` on two integers gives a `QQ`, so I would truncate with `DIV`. To divide
  in floats, I would write `(1.0 s) / n`, or `asRR64` on each `ZZ64` operand.
  `^` answers its base's type and raises at a negative exponent, so I would
  write `2.0^(-1)`.
- Until the switch-over, compiled tests can use none of these: `QQ`, `Index`,
  `/` on integers, `big`, the low-bits functions that keep the type, or
  `asRR64` without parentheses.
- Limits: the section gives no table of coercions (2.9). It does not say the
  default of a folded constant that came from radix-point numerals (2.2).

### Reductions and comprehensions (118-130)

- In a program for both paths, I would write the static argument of `SUM`,
  `PROD`, `BIG MAX` and `BIG MIN` wherever the result lands at a method's
  return type, a field, a top-level variable or an assignment (R-1008). I
  would always write both static arguments of `BIG MIN_MAX` (R-1007).
- Under walk, I would expect an empty `SUM` with no declared type to give 0,
  and an empty or filtered `SUM` at a group that is not a number type to end
  in `CastError`.
- In a reduction that I declare, I would type `simpleJoin` at `R`, not at
  `Any` and not untyped. I would not copy the team's tests.
- Limits: the section does not say what `BIG MAX` gives on an empty generator
  (2.10).

### Implementation limits (132-138)

- I would never rely on walk to find a type error. I would never write a
  `Maybe` as an `if` condition.
- I would write every parameter type.
- I would never write the implicit strided subscript `[:b:c]`. I would write
  the left end, `l:b:c` (my inference: the section names the defect but not
  this fix).

## 2. Passages that would send a worker wrong, read two ways, or use a term the core does not give

1. **Line 116 against line 101: the cause of a static error in `7 / 2`.**
   *Medium.* Line 101 folds every expression of numerals alone before the
   checker, on both paths. A quotient that is not whole stays a `QQ`
   constant. So a compiled `7 / 2` never reaches `/`: it fails because the
   prelude has no `QQ` (line 89), not because "the compiler's prelude
   declares `/` only at `RR64`". The cause that line 116 gives would lead a
   worker to misjudge `/` on numerals against `/` on variables.
2. **Line 101: the default of a folded constant that came from radix-point
   numerals.** *Medium.* Line 101 says "A quotient that is not whole ...
   defaults to a `QQ`". Line 97 says a numeral with a radix point defaults to
   `RR64`. For `lr = 0.01 / 4` or `x = 0.5 * 3`, the section does not say
   which default applies. This matters for microGPT's constants: a `QQ`
   default means slow rationals and type mismatches.
3. **Line 48: `Index` in a program that must compile today with the default
   library.** *Medium.* The line says to write `I extends Index` for walk and
   for the one library. The checker of the one library refuses the generic
   without the bound. The compiler's prelude has no `Index`, so a program
   that names it does not compile. So no single text works on both paths
   today, and the section does not say which to write. (Perhaps: leave the
   bound out until the switch-over.)
4. **Line 7: choosing an `XXX` test or a plain test needs the rule's
   answer.** *Medium.* These R-sentences give the departure but not what the
   rules decide:
   - R-1016 (107): what `a = 0` should give for `a: Any`;
   - R-1211 (55): `(1,2) < (1,2.5)`;
   - R-923 (64): whether the rules require `=` on tuples of four or more;
   - R-675 (83): a negative size exponent on the compiled path;
   - R-962 (97): a `nat` of 2^31 or more;
   - R-716 (126): an empty `SUM`;
   - R-1008 (122-124): which path's type is correct.
5. **Line 7 against lines 64, 110 and 114: sentences that are both limits of
   the switch-over and R-cited.** *Medium-low.* R-908, R-349, R-441 and R-523
   are limits of the compiler's library. Some open "Until the switch-over";
   the sentences after them carry the R tag. One rule of line 7 asks for a
   test; another says not to fix the prelude. The line does not say whether
   such a row gets an `XXX` test.
6. **Lines 5-7: what to cite for an untagged rule.** *Medium.* The core
   requires a source for each claim (a brief, a record entry, or a primary
   source). "Build on a sentence without one, but do not cite it as a
   decision" leaves open whether I cite the skill or must reproduce the rule
   from a primary source first.
7. **Line 5: "Each bold rule states the rule of this tree".** *Medium-low.*
   Several bold sentences state departures or walk's behaviour instead of a
   rule:
   - 138 ("takes the wrong elements", R-609);
   - 122 ("the two paths fix ... from different places": which is the rule?);
   - 15, 17 and 134.

   A worker who follows line 5 could take line 122's divergence as intended.
8. **Line 24: the fix for a program's own operator.** *Low-medium.*
   `excludes { Number }` removes the overlap only when the trait's operator
   takes the trait at both positions. If its other operand is a number (for
   example `opr +(self, n: ZZ32)`), the position against an array still
   overlaps. The line also does not say whether `+`, `-`, `MIN` and `MAX` are
   the only operators the library declares between arrays and numbers
   (`*`? juxtaposition?).
9. **Line 116 and core line 134: which coercions exist.** *Medium-low.* The
   core says "A wider type declares a `coerce` from each narrower one" and
   does not define "wider". The orientation says no coercion carries a
   `ZZ64` into `RR64`, but gives no table. A worker cannot tell whether
   `NN64`, `ZZ`, `NN32` or `RR32` coerces into `RR64`, which decides whether
   `(1.0 n) / m` works.
10. **Line 130: an empty `BIG MAX`.** *Medium.* "lifts its elements to
    `Maybe[\R\]`" and "still answers `R`" leave open what an empty generator
    gives: an error, `Nothing`, or an identity.
11. **Line 124 against line 74.** *Low-medium.* "So as a call's argument, a
    reduction sums in its body's type on both paths" holds only where the
    enclosing call is accepted as written. Where the call fails, line 74 has
    the checker type the argument again against each parameter type, and
    walk does not.
12. **Line 43: "which the rule accepts".** *Low.* The line does not say which
    rule: the Return Type Rule, or the rule that a redeclaration replaces.
13. **Line 81: "The checker reads an `extends` entry with any other `where`
    clause as unconditional, without a message."** *Low-medium.* It is
    untagged, so line 5 makes it a rule to build on. It reads like a gap,
    and a worker could rely on it.
14. **Line 85: `N[\n\]`.** *Low.* The line does not say that `N` is a type
    declared in `NatReflect`. Line 83 uses `N[\b0\]` as if it were an example
    name.
15. **Line 38: `comprises { ... }`.** *Low.* The core does not give the
    ellipsis clause, and the line does not say what it means.
16. **Terms not defined in the core or here.** *Low.*
    - "extenders" (30);
    - "the count stage" (48), which the core only names;
    - "meet" (13, 24), which the core uses but does not define, while it does
      define "join";
    - `BIG //` (130).
17. **Line 30 against core line 130.** *Low.* The core says "a third covers
    their meet"; line 30 lets several declarations cover it together. The
    core's wording should follow.
18. **Line 93: "a numeral type has no getters".** *Low.* This can read as
    "a numeral takes no getter", although line 97 runs `(2.5).asRR64`.
19. **Line 55.** *Low.* `StandardPartialOrder` is written bare, while
    `StandardTotalOrder[\E\]` has its argument.
20. **Line 112, last sentence.** *Low.* "In generic code over `T extends
    Number`, declare your function once for each number type instead" reads
    as self-contradictory. It means: instead of generic code.
21. **Line 136, R-405.** *Low.* The line does not say whether the row
    records walk running a parameter without a type, or walk failing in a
    method that implements an abstract one.
22. **Line 19.** *Low.* The duplicate rule names only the checker's refusal.
    Walk's behaviour is not given.
23. **Lines 1 and 3.** *Low; this concerns the process.* The file calls
    itself "This part", with the title "What the revival changed in the
    team's Fortress". The core points to it as `revival-changes.md` (core
    lines 4, 71, 133, 134, 195 and 204). If it becomes the orientation, those
    pointers and its self-description must change together.

## 3. Repair history, and detail that changes no action and prevents no misunderstanding

I found no dated or batch-level repair history: no "formerly", "was fixed"
or "since". The team-history mentions ("the team's `x =>`", "The team's tests
declare `simpleJoin` so", "Not allowed" examples) each prevent a copy, so
they stay.

- **Line 7: the F-N sentence.** *Medium.* No F-N appears in this file. Keep
  it only if other parts that the orientation governs cite F-N.
- **Line 43: the sentences from "With the reading of the exclusion test"
  through "in a program's own component".** *Low-medium.* They justify why
  the library's generic `+` and `-` are valid. Only the clause "walk loads
  such a pair in a program's own component" bears on a worker.
- **Line 134: "Walk will run the checker only after the switch-over
  (P-12)".** *Low-medium.* This is a plan, and nothing a worker does today
  changes with it.
- **Line 93: "The compiler's prelude follows the same design (P-37)".**
  *Low.* No action follows from it.
- **Line 15: "It compares declared domains ... the instances that the call
  makes."** *Low.* It describes a mechanism. The action is in the bold
  sentence and in line 17.
- **Line 32: the last sentence (R-1106).** *Low.* "Some forms" gives no form,
  so it changes nothing without `compiler.md`. Name the form or drop it.
- **Mechanics of the compiler's library that a worker must not fix.** *Low.*
  The only useful action they carry is "avoid in compiled tests":
  - line 114, the Java exception at a zero base;
  - line 64, the last sentence (R-908);
  - line 83, the last sentence (R-675).
- **Lines 68 and 122.** *Low.* They restate core line 133 (walk's
  instantiation, `OPEN`, the join). This is harmless, but it lengthens the
  file.
