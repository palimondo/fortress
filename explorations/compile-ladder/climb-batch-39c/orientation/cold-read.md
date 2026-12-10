# Cold read of the orientation (climb-batch-39c)

Read: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md` (the core), and
`explorations/compile-ladder/climb-batch-39c/orientation/orientation.md`
(the file read). Nothing else was opened. Line numbers are the file's.

## 1. What I would do differently, section by section

### Preamble (L1-11)

- Take a sentence with a P-N as the curator's decision and do not argue it
  without new evidence. Take a sentence without one as a fact of the tree.
  When I cite such a fact, cite code or a test, not a POSITIONS entry.
- In a conflict between team sources, the later decision wins: the papers
  win over the Working Draft (`Specification-1.0-frozen/`). Never copy a
  Working Draft example that `Specification/` marks "Not allowed". Do not
  trust a team note, a team test or my own memory of Fortress about walk.
- A path that departs from a rule, or a difference between the two paths, is
  a defect. Record it or fix it as `tests-writing.md` says. Explore only when
  no rule here and no ledger row decides the case.
- A program that runs on one path is not proven valid. When walk refuses a
  program at load, look up the case in `interpreter.md` before changing the
  program or walk.
- "Silent defect" means at least one path gives no error, so check the case
  on the other path.
- Test these rules on the compiled path with `FORTRESS_LIBRARY=one`. Without
  it, the compile checks against the prelude, which lacks `QQ`, `Index`, `=`
  over `Any` and integer `/`. Never fix a gap in the prelude.
- Limits: the section does not say which source wins between `Papers/` and
  the revised `Specification/`. It does not say whether a P-N rule is already
  built on both paths.

### Dispatch and overloading (L13-32)

- Overloads may differ only in the bounds of their static parameters.
  Specificity is judged on declared domains. The most specific declaration
  runs, whatever order the declarations are written in.
- Read exclusion over the whole tuple of parameter types, with a shared `T`
  linking positions.
- Never declare a top-level function that is more specific than a functional
  method of the same name, even in the same component. Walk does not catch
  this, so check it with `fortress compile`.
- Never declare two functional methods with equivalent parameter types, and
  never declare a method in one trait both abstract and with a body. If an
  object inherits an abstract method from one trait and its body from
  another, declare the method in the object.
- Give a program's trait that declares its own functional `+`, `-`, `MIN` or
  `MAX` `excludes { Number }`. If the trait extends `Number`, give it
  `excludes { HasRank }` instead, or put the operator in an object. Walk
  refuses the program at load otherwise ("fails the Meet Rule"). The checker
  accepts it against the library's operator (R-918), so the compiled path is
  no check here.

### Traits and objects (L34-60)

- Check the exclusion rule (no type extends two instantiations of one generic
  trait) with the compiled checker. Walk runs a type that breaks it (R-416).
- Write `override` only where my parameter types are strictly wider than the
  inherited ones. To replace an inherited method at the same parameter types,
  declare it again without `override`. An `override` that overrides nothing
  in the library stops every program under walk.
- A `comprises` clause need not list every direct subtype. Several narrower
  bodies that together cover an inherited abstract method define it.
- In a self-typed trait, use `self` as `T[\X\]` and `X` with no cast. A type
  that extends `T[\A\]` must itself be an `A` (walk does not check, R-893).
- Bound every index parameter by `Index`, except when compiling against the
  prelude, which lacks `Index`. Use `ZZ32` for integer subscripts. `m[i, j]`
  passes one tuple index.
- Give every value object compared with `=` its own `=`. The default is
  `SEQV`, which compares a string field by identity. Do not use `≡` as
  equality. Avoid `=` on tuples of four or more elements that hold strings
  (R-923). Two string literals with the same text are the same object, so a
  test of equality on literals proves nothing about computed strings.

### Static parameters, `where` clauses and sizes (L62-78)

- Expect an unfixed type parameter to be narrowed by the expected type,
  including the expected type of an argument position when no overload
  applies as written (`takesBox64(mk())`).
- Write products of sizes in the same order everywhere, because `s0 s1` and
  `s1 s0` compare unequal.
- Use only the three built `where` forms. Do not rely on a conditional
  extension at run time (R-774), or on walk enforcing a method's condition on
  a dotted call (R-777, R-1313).

### Numbers (L80-112)

- Never extend a built-in number type. Declare my own number type below
  `Number`.
- Translate the team's `Int`, `Long`, `Float`, `BigNum` and `UnsignedLong` to
  `ZZ32`, `ZZ64`, `RR64`, `ZZ` and `NN64`. Write a catch-all `typecase` arm as
  `x: Any =>`. Check every name in a tuple arm (R-1064).
- Write numerals without exponents. Rely on exact conversion of a numeral at
  a typed place (`u: NN32 = 5`, `q: QQ = 0.1`). Remember that an untyped
  binding keeps the default, so `x = 0.1` stays `RR64`.
- Give my own number type a numeral coercion for numerals, a coercion from
  `ZZ32` or `QQ` for folded constants, and a prefix `-` for negated numerals.
- Give every test of run-time arithmetic at least one variable operand,
  because constant expressions fold exactly before the checker.
- Write lossy conversions out (`x.asRR64`). Expect a generic call to promote
  to the narrowest common coercion target, and "Ambiguous coercion" when
  nothing is most specific.
- Expect `k(5)` to pick `k(x: NN32)` over `k(x: Any)`. Do not rely on `g(5)`
  picking `g(x: NN32)` over a generic overload (R-1017).
- Use `asZZ32` and the other getters for checked conversions, and `narrow`,
  `widen`, `signed`, `unsigned` and `big` for low-bits conversions. On `ZZ`,
  only `big` and the getters apply.
- In code generic over `T extends Number`, expect no operations. Write one
  function per number type. Convert before comparing a `ZZ64` with an `RR64`:
  `=` between them is silently `false`.
- Never write an integer base with a negative exponent. Use `DIV` for
  truncation, because integer `/` gives a `QQ`. Make an operand a float for a
  float quotient.

### Reductions and comprehensions (L114-118)

- Write the static argument on `SUM`, `PROD`, `BIG MAX` or `BIG MIN` whose
  value goes into a method's return, a field, an assignment or a top-level
  variable, because the paths differ there (R-1008).
- Write my own reduction without an identity as an
  `AssociativeReduction[\R\]` with `simpleJoin` at `R`, never at `Any`. Do
  not copy the team's tests.

### Implementation limits (L120-124)

- Write every parameter type.
- Under walk, avoid an implicit strided subscript `[:b:c]` (R-609).

## 2. Passages that would send a worker wrong, read two ways, or use a term the core does not give

1. **L7, "Where the two paths differ, the difference is a defect, not a rule
   (P-180)", against walk's static checks.** High confidence. The core (L76)
   says a program that runs under walk can be ill-typed. The core treats this
   as walk's design until the switch-over. The file itself states path
   differences of this kind without calling them defects: L49 ("Walk checks
   no static types, so it runs the code without the bound. The checker
   refuses it"), L98 ("Walk converts a value other than a numeral by its
   run-time type; the checker chooses statically") and L122 (walk runs a
   parameter without a type). It does call other cases of the same kind
   silent defects: R-416 and R-893 at L36 and L47. A worker cannot tell
   whether "walk accepts what the checker refuses" is a defect to record or
   the expected state. Read literally, P-180 sends a worker to record every
   static check that walk lacks.
2. **L64, the P-51 sentence.** High confidence, reads two ways. Take "If no
   declaration of the enclosing call applies as written, a call written as
   its argument takes as its expected type each such declaration's parameter
   type at that position." It leaves open which declarations "each such"
   covers. It leaves open what "as written" excludes. It does not say what
   happens when different declarations give different expected types. Only
   the example makes the rule usable. The file also does not say whether
   walk does this. L3 says a rule holds on both paths unless it names one,
   but the core (L133) says walk leaves some such cases at `Bottom`, and
   L64's pointer goes only to the checker's gaps.
3. **L3, "Build on it. When you cite it, cite the code or a test that shows
   it, not a POSITIONS entry."** Medium confidence. The referent of "it" is
   unclear: a fact sentence, or any rule. Nothing says what to cite for a
   sentence that has a P-N. The core lists "an entry of the record" as a
   valid citation, so the ban on POSITIONS entries reads as a contradiction
   if "it" means every rule. "Build on it" also sits uneasily with the core's
   "Reproduce a behaviour before you explain it".
4. **L5, "The team's later decision wins over its earlier one (P-26), so the
   type papers win over the Working Draft."** Medium confidence, a gap. The
   sentence ranks the papers and the Working Draft but not the papers and the
   revised `Specification/`, which is the conflict a worker will actually
   meet.
5. **L7, "If no rule here decides the case and no ledger row holds it,
   explore it."** Medium-low confidence. The core's test is wider: the record
   (POSITIONS and FACTS too) does not settle the question. Read alone, this
   sentence sends a worker to explore a case that an uncited P or F entry
   already settles.
6. **L17, P-152 example.** Medium confidence. Read plainly,
   `P[\T\] excludes { Q[\T\] }` already makes the first parameters exclude
   each other, so the example seems to need no new rule. The point must be
   inferred: the clause excludes `Q` only at the same `T`, and the shared
   `Box[\T\]` forces one `T`. The example never shows a case that the rule
   accepts and plain exclusion would refuse.
7. **L19, R-1385, "walk runs such a plain top-level function, and a generic
   one beside a functional method of a trait without static parameters".**
   Medium confidence. "Without static parameters" can attach to the trait or
   to the function, so it is unclear which cases walk does refuse. "Plain" is
   not defined; it presumably means non-generic.
8. **L26, "An abstract functional method is such an overload".** Medium
   confidence. "Such" can mean "one that neither excludes nor nests" (false
   as a general claim) or "it counts as an overload; abstractness gives no
   exemption". The example `h(self): ZZ32` does not show that it is
   abstract. It also does not say why `S` and `String` overlap. The next
   sentence's reason ("because a type can extend both the trait and
   `Number`") covers only the number side of the overlap. It does not explain
   the second remedy (`excludes { HasRank }`).
9. **L84, R-1064, "In a tuple arm, an undefined name binds any element, with
   no message, so under walk ...".** Medium confidence. This is a defect that
   gives no error, but it is not marked "Silent defect" as L9 says such
   passages are. The first clause names no path, so by L3 it holds on both;
   the example names walk. A worker cannot tell whether the compiled path
   shares it.
10. **L116, R-1008.** Medium confidence. The remedy, writing the static
    argument, is only implied by "without a written static argument". Its
    syntax (where `[\RR64\]` goes in `SUM[j <- 0#4]`) is not given. "The
    checker sums in `RR64`" names the checker for what the compiled code
    does. The opening "at some declared types" is vague; the next sentences
    carry the content.
11. **L124, R-609, "`[:b:c]`, with the upper bound `b`".** Medium-low
    confidence. The file does not say whether the bound is inclusive, and the
    example (`"abcdef"[:3:2]` is `"ac"`) gives the same result either way. A
    Python-trained reader assumes it is exclusive. No workaround is stated;
    presumably write the lower bound.
12. **L15, "at every instance that the argument types allow"**, and the term
    "instance" throughout (L15, L17, L64). Medium-low confidence. "Instance"
    means an instantiation of static parameters here, but the core uses
    "instantiation" for that and "instance" for an object of a class (L113).
    At L15 the reader must guess which instances count: those where some
    argument type lies in both declared domains.
13. **L21, "equivalent parameter types are duplicates, wherever `self`
    stands".** Medium-low confidence. "Wherever `self` stands" can mean at
    different positions in the parameter list, or in different traits.
    "Equivalent" (as opposed to equal) is not defined.
14. **L38, "To replace one at its own parameter types"; "An `override` in a
    trait also overrides in every type below it."** Medium-low confidence.
    "Its own" can refer to the inherited declaration or to the new one. The
    second sentence supports no action I can see. It could mean that
    subtypes need not repeat `override`, or something else.
15. **L40, "the clause need not name each direct subtype".** Medium-low
    confidence. It can mean that an unlisted direct subtype must lie below a
    listed type, which "hold every value" implies, or that subtypes are
    unconstrained.
16. **L49, `Index`.** Medium-low confidence. "Write `I extends Index` ... in a
    generic of your own that runs under walk or is checked against the one
    library" is safe only when read with L11, which says the prelude lacks
    `Index`. The sentence itself does not say "not when compiling against the
    prelude". The file does not say what a `ZZ64` subscript does under walk.
17. **L54, "a float by its bits".** Medium-low confidence. A reader who
    does not know whether `RR64` declares its own `=` may conclude that
    `0.0 = -0.0` is `false` and `NaN = NaN` is `true` for plain floats. The
    passage means `SEQV`, for example inside a value object without its own
    `=`.
18. **L66, "Sizes are compared by their written form: `2 3` is `6`".**
    Medium-low confidence. The example contradicts the phrase "written form"
    unless constants are evaluated and only symbolic products are left
    unnormalised. The rule names no path; presumably only the checker
    compares sizes.
19. **L70, "an `extends` entry under a `where` clause of trait constraints
    alone".** Medium-low confidence. The core gives neither the syntax nor
    "trait constraint", so a worker cannot tell which `where` clauses count
    as the built form and which fall under F-255.
20. **L98, "Promotion instantiates ... at the narrowest type ..., not at a
    join such as `Number`".** Low-medium confidence. The core (L133) says
    walk instantiates an unannotated reduction or comprehension at the
    join. A reader may take the two as contradictory; the file does not say
    that promotion is for calls only.
21. **L96, "A negated numeral, as `-3`, is the type's prefix `-` on the
    coercion's result for `3`."** Low-medium confidence. It follows a rule
    about folded constants, so it reads either as an exception (`-3` is not
    folded) or as an example. It does not say that it applies only to a
    program's own number type.
22. **L82, "Declare a program's own number type below `Number` (P-160)".**
    Low confidence. L26 cites P-160 as the Meet Rule decision. Either P-160
    covers both, or this citation is wrong. A worker who cites it cannot
    tell.
23. **L122, "the one api declaration at its parameter types".** Low
    confidence. "One" collides with the core's term "one library"; here it
    means "the single".
24. **L94, "a result that can be `-0.0`".** Low confidence. In a fold the
    inputs are constants, so "can be" presumably means "is".
25. **L17 and L40, pointers to `interpreter.md`, "What walk checks", for
    rules that hold on both paths.** Low confidence. A compiled-path worker
    loads `compiler.md`, not `interpreter.md` (core L204), and so misses the
    detail.
26. **Section titles.** Low confidence. "Reductions and comprehensions" holds
    no rule on comprehensions. "Implementation limits" holds a silent defect
    (R-609), not a limit.
27. **Terms that the core does not give but a worker can guess:**
    `typecase` (L84), the range `0#4` (L116), "expected type" (L64, L116),
    "meet" (L26), "trait constraints" (L70) and `Maybe` (L118). Low
    confidence that any of them misleads, except "trait constraints" (item
    19).

## 3. Repair history, or detail that changes no action and prevents no misunderstanding

I found no repair history: no passage narrates a fix, a batch or an earlier
state of the revival. The comparisons with the team's Fortress (the Working
Draft, team tests, `Int`/`Float`) prevent copying errors, and I would keep
them. Candidates for cutting or moving to a part file:

1. **L86, what `n`, `m`, `r` and `v` mean in `NaturalNumeral[\n, r, v\]` and
   `RadixPointNumeral[\n, m, r, v\]`.** This changes an action only for a
   worker who writes a numeral coercion. `library.md` already holds the form
   (L92 points there). Medium confidence that it belongs there. "Both lie
   below `Numeral`, a sibling of the number types" changes no action.
2. **L19, the sub-cases of R-1385** ("and a generic one beside a functional
   method of a trait without static parameters"). The action is the same for
   every sub-case: do not write it, and check it with the compiled checker.
   Low-medium confidence.
3. **L118, "The library lifts their elements to `Maybe[\R\]` inside the
   reduction".** This is mechanism. The fact that prevents the
   misunderstanding is "still answers `R`". Low confidence. The file is
   silent on what `BIG MAX` does over an empty generator, which would change
   an action.
4. **L94, the full list of operators that the fold covers and leaves
   alone.** The action ("a test of run-time arithmetic needs a variable
   operand") does not depend on the list. The list matters only for
   predicting whether a given constant expression folds, so it could move to
   `library.md`. Low confidence: it does explain run-time
   `DivisionByZero` from `1/0`.
5. **L11, "and some conversions and powers" at the end of the list of
   prelude gaps.** It is too vague to act on, and `compiler.md` has the list.
   Low confidence.
