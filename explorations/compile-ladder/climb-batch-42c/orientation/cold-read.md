# Cold read of the orientation (climb-batch-42c)

Read: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md` (the core) and
`explorations/compile-ladder/climb-batch-42c/orientation/orientation.md`.
Nothing else was opened. Line numbers are those of `orientation.md`. "The core"
means `SKILL.md`.

The brief names "Astra's two questions" without stating them, and the core does
not give them. Part 3 uses the brief's own gloss: does the passage change an
action, and does it prevent a misunderstanding? A passage that does neither is
listed.

## 1. What I would do differently, by section

### Preamble (lines 3-11)

Rules as I now hold them:

- A rule holds on both paths unless it names one. A sentence with a P-N is a
  curator decision; one without is a fact of the tree, cited by code or a test,
  not by a P-N.
- The team's later decision wins (P-26): the type papers beat the Working Draft
  (`Specification-1.0-frozen/`), and `Specification/` is being revised to follow
  them. I would not copy a frozen-spec example that `Specification/` marks "Not
  allowed". Team notes, team tests and my training may be right about the team's
  walk and wrong here.
- A path that departs from a rule has a defect, and so does any difference
  between the paths (P-180). I record it as `tests-writing.md` says. If neither
  a rule nor the record settles a case, I explore.
- One path accepting a program does not make it valid, and walk's load check
  refuses some valid programs. Before changing a program or walk over a load
  refusal, I look up the case in `interpreter.md`, "What walk checks".
- R-N is a ledger row (a defect, or a case no rule decides). An F-N cited in its
  place is a known defect: I test it as for a row and cite the F-N. "Silent
  defect" means no error on at least one path.
- The rules are those of the one library. On the compiled path I would compile
  with `FORTRESS_LIBRARY=one` to test a rule. Without it the compiler's prelude
  lacks `QQ`, `Index`, `=` over `Any`, and `/` beyond `RR64`, and I would not fix
  the prelude.

Limit: it is unclear whether P-26 lets me settle a new conflict between team
sources by date myself (see 2.3).

### Dispatch and overloading (lines 13-32)

- Overloads may differ only in their static parameters' bounds (P-45). The
  core's overloading checks (exclusion, strict specificity, a covering meet, the
  Return Type Rule) apply to declared domains: the argument types accepted at
  some instantiation within the bounds. The return type rule must hold at every
  instantiation the arguments allow. The most specific declaration runs,
  whatever the declaration order. I would stop reasoning as for a
  first-match `match`.
- For generic declarations, exclusion is judged over the whole tuple of
  parameter types (P-152). Distinct instantiations of one generic type share no
  value.
- A top-level function must not be more specific than a functional method of
  its name, even in the same component. Instead I would make it a functional
  method of the subtype, or rename it. Limit: against a `FortressLibrary`
  functional method (such as `Vector`'s `+`) neither path refuses it, and the
  paths then run different code (R-1425). So I must check this myself.
- Functional methods with equivalent parameter types are duplicates, wherever
  `self` stands. A trait may not declare a method both abstract and with a body
  at the same types. An object that inherits the abstract method from one trait
  and the body from another must declare the method itself, unlike in Scala
  (P-149).
- The Meet Rule reaches the library's array-number `+`, `-`, `MIN` and `MAX`
  (P-160). A trait of mine with its own functional operator among these gets
  `excludes { Number }`. If it extends `Number`, it gets `excludes { HasRank }`
  instead, or I declare the operator in an object. Limits: walk refuses an
  offender only with an empty cache (R-342), and the checker accepts one against
  `FortressLibrary` (R-918). So no path reliably tells me, and I would add the
  clause proactively.

### Traits and objects (lines 34-60)

- Only the checker enforces the exclusion rule. Walk runs a type that extends
  two instantiations of one generic trait (R-416).
- `override` widens. It overrides only an inherited declaration whose parameter
  types are strictly narrower than its own. To replace a method at the same
  types, I redeclare it without `override`. The overriding return type must be a
  subtype. An `override` that overrides nothing is refused on both paths, so a
  Java-style `override` in the library breaks every walk program. This is the
  largest change to my habits in the section.
- `comprises` lists types that together hold every value of the trait. It need
  not name each direct subtype (P-60). Several bodies, each at or below an
  inherited abstract method's parameter types, together define that method if
  they cover it (P-147).
- In a self-typed trait, `self` is `T[\X\]` met with `X`, so I return `self` as
  an `X` without a cast. Any type that extends `T[\A\]` must be an `A`. Only the
  checker enforces this (R-893).
- Index parameters are bounded by `Index` (P-156). Of the integer types only
  `ZZ32` is an `Index`, so I would convert a `ZZ64` index. A tuple of `Index`
  values is one `Index`, so `m[i, j]` passes a single index.
- Where a type declares no `=`, `=` is `SEQV` (P-168). Value objects compare
  field by field. Reference objects, strings included, compare by identity. A
  string's own `=` compares text. String literals of one text are one object.
  `≡` is for booleans only. So I would give every value object with a string
  field its own `=`, and test it with computed strings, not literals. I would
  not trust `=` on tuples longer than three (R-923).
- Pairs, triples and lists are ordered only where their elements are (P-154).

### Static parameters, `where` clauses and sizes (lines 62-79)

- An unfixed type parameter takes its bound, narrowed by the expected type
  (P-48). When no declaration of `f` fits `f(g(x))`, `g(x)` is retried with each
  declaration's parameter type as its expected type (P-51). Limit: whether walk
  narrows too is unclear (see 2.9).
- Sizes compare by written form: numerals multiply out, but `s0 s1` is not
  `s1 s0`. I would write symbolic size products in one fixed order.
- Only four `where` forms are built (P-151): a conditional `extends` whose
  clause binds no variable and states only `T extends SomeTrait`; a function's or
  method's condition on static parameters, checked at the call; a `where`
  variable in `comprises`; and a size condition, checked where its sizes are
  numerals. I would use no other form. Limits: the checker reads another form on
  `extends` as unconditional (F-255). Both run times apply a conditional
  extension at every instantiation (R-774), so I would not rely on run-time
  dispatch to honour one. Walk does not check a dotted call against a method's
  constraint (R-777, R-1313).

### Numbers (lines 81-113)

- Every built-in number type but `QQ` is a value object, and none can be
  extended. `QQ` is a trait over `Ratio`. My own number type goes below `Number`.
- `Int`, `Long`, `Float`, `BigNum` and `UnsignedLong` are gone. I would write
  `ZZ32`, `ZZ64`, `RR64`, `ZZ` and `NN64`. A `typecase` arm for any value is
  `x: Any =>`. Every tuple element in an arm takes a type, as in
  `(n: ZZ32, s: String) =>`. A bare name, even beside typed elements, fails
  (R-1418).
- Numerals have no exponent (R-14 holds it, so I would file no row). I would
  write the digits out, or `1.0 / 10^9`. `10^(-9)` raises `IntegerOverflow`.
- At a typed place a numeral converts exactly (integer types, `QQ`) or with one
  rounding (`RR64`, `RR32`). One out of range is refused: by the checker
  statically, by walk when the place runs. Elsewhere it takes its default:
  `ZZ32`, or `ZZ64` or `ZZ` when it does not fit, and `RR64` with a radix point.
  The default sticks to the value. Numerals alone that fix a type parameter
  choose the narrowest common default.
- My own number type takes numerals only through a numeral coercion over
  `NaturalNumeral[\n, r, v\]`. Its static arguments are naturals of any size and
  default to `ZZ`. A `where` clause bounds them. Coercions do not chain, so a
  folded constant such as `2 + 3` or `10/20` also needs a coercion from its
  default type (`ZZ32`, `QQ`).
- Expressions of numerals alone fold exactly, so `2147483647 + 1` is a `ZZ64`
  and `0.1 + 0.2 = 0.3` is `true`. Excluded from the fold: wrapping, saturating,
  bitwise and shift operators, division by zero, an integer base at a negative
  exponent, results that may be `-0.0`, and powers and `CHOOSE` beyond the
  bounds. To test run-time arithmetic, I would always use a variable operand.
- Implicit conversion happens only where it is exact. I would write
  `x.asRR64` for a `ZZ64`. A generic call promotes to the narrowest type that
  all its arguments coerce into, not to their join. "Ambiguous coercion" stops
  both paths, unless one candidate takes the numerals at their default type.
- A numeral may run a strictly narrower overload (`k(5)` runs `NN32` beside
  `Any`), but not a sideways one (`f(1.5)` runs `RR64`, not `RR32`). Limit: it
  does not run a non-generic overload beside a generic one (R-1017).
- Integer conversion: `asZZ32` and its kin are checked. `narrow`, `widen`,
  `signed`, `unsigned` and `big` keep the low bits. From `ZZ`, I would use
  `z.asZZ32`.
- `Number` declares nothing, so I would write no arithmetic generic over
  `T extends Number`. Instead I would declare it once per type. Across number
  types, `=` works only where a coercion exists. `ZZ64 = RR64` is silently
  `false`.
- Integer `^` answers the base's type. At a negative exponent it raises, except
  for 1 and -1, and 0 raises `DivisionByZero`. For a fraction I would use a
  float or `QQ` base. In my own number type I would dispatch the exponent with
  `typecase`.
- Integer `/` answers a `QQ`. I would truncate with `DIV`, and get a float by
  making one operand a float. Milliseconds are `nanoTime() DIV 1000000`.

Most of my Java, Scala and Haskell number habits change here.

### Reductions and comprehensions (lines 115-119)

- Without a written static argument, the checker gives `SUM`, `PROD`,
  `BIG MAX` and `BIG MIN` the place's expected type. Walk uses only a local's
  declared type or a function's return type, so in a method, a field, an
  assignment or a top-level variable the two paths sum in different types
  (R-1008). I would bind such a reduction to a typed local, or write its static
  argument. That second step is my inference: the text does not show it.
- A reduction without an identity extends `AssociativeReduction[\R\]`, with
  `simpleJoin` at `R`. I would not copy the team's tests, which declare it at
  `Any`.

### Implementation limits (line 123)

- I would write every parameter type, even where Scala would infer one from the
  overridden method. The paths treat untyped parameters differently, and the
  differences are defects (R-405). A return type may be omitted: it then comes
  from the single api declaration at those parameter types, else from the body.
- At load, 'does not define an abstract method declared in type' is a symptom
  of an untyped parameter in a trait's method. I would read it that way.

## 2. Passages that send a worker wrong, read two ways, or use a term the core does not give

2.1. **Line 3 vs. lines 21, 36, 83: the P-N convention.** Line 3 says a
sentence with a P-N states a curator decision. But "Only the compiled checker
refuses a type that extends two instantiations of one generic trait (P-43,
P-97)" (line 36) reports a defect under "Silent defect (R-416)". "Both paths
also refuse these (P-149)" (line 21) and "is a value object (P-178)" (line 83)
also report tree behaviour. A worker who follows line 3 cites a P-N for path
behaviour that needs a test cite, or reads a defect as a decision. Repair:
state that a P-N names the decision a rule carries out, and that what a path
does is cited by a test; keep P-Ns out of defect sentences. Confidence:
medium-high.

2.2. **Line 7 (P-180) vs. walk's missing type check.** Line 7 says any
difference between the paths is a defect. The core (line 77) says walk checks no
static types until the switch-over. The orientation marks some resulting
differences as defects: R-416, R-893, R-405. It leaves others unmarked:

- line 49: walk runs code without the `Index` bound, and the checker refuses it;
- line 111: walk runs an `AnyIntegral` `^` body, and the checker refuses it;
- line 99: walk coerces by run-time type, and the checker statically;
- line 119: walk refuses `simpleJoin` at `Any`, and the checker is not stated.

A worker cannot tell whether "walk runs what the checker refuses" is a defect to
record, or is expected until the switch-over. Either reading sends work the
wrong way: rows for every static gap of walk, or real defects ignored. Repair:
say which it is, or mark each case. Confidence: medium-high.

2.3. **Line 5, P-26.** It is unclear whether P-26 ("later decision wins") is
the curator's decision that settles any conflict between team sources. If it
is, a worker would choose the later source themselves. If not, they must
explore, as the core's "When to explore" says for a conflict that no decision
settles. Line 5 applies P-26 only to the papers against the Working Draft.
Confidence: medium.

2.4. **Line 7, "Record or fix it".** A worker building to a brief may read this
as licence to fix a defect outside the brief. The core sends an unknown gap to
exploring, and a known one is not the worker's unless the brief says so.
Confidence: low-medium.

2.5. **Line 9 vs. line 111, F-510.** Line 9 says an F-N cited in place of a row
names a defect. At line 111, F-510 follows "as `ZZ32`'s `^` does in
`Library/FortressLibrary.fss`", where it reads as the cite for the library's
practice. If it names a defect, the text does not say which one. Confidence:
low-medium.

2.6. **Lines 87, 95, 111: the default type of a folded constant with a radix
point.** Line 87 advises `1.0 / 10^9`, and line 111 advises `2.0^(-1)`. Line 95
says "A quotient that is not whole stays `n / d` and defaults to `QQ`", and that
another result "takes its default". It never says whether a radix-point operand
makes that default `RR64`. So `eps = 1.0 / 10^9` reads as either an `RR64` or a
`QQ`. If it is a `QQ`, then `x + eps` for `x: RR64` has no exact implicit
conversion (line 99), and the advised idiom breaks in an untyped binding.
Repair: state the default, and show the untyped binding. Confidence: medium
(the text supports both readings).

2.7. **Line 49, `Index` under walk.** "Write `I extends Index` … in a generic
of your own that runs under walk" sits beside "Walk checks no static types, so
it runs the code without the bound." It reads either as "always write it" or as
"walk-only code may omit it". Repair: always write it, because the checker
refuses its absence and walk will check types after the switch-over.
Confidence: low-medium.

2.8. **Line 32, R-342: no action, and no cache named.** "Walk refuses … only
with an empty cache, and loads it with a filled one" names no cache, and it
gives no action. A worker who checks a trait against the Meet Rule with a warm
cache sees a load and concludes the program is valid. Repair: say "test a load
refusal with an empty private caches folder", citing `build-and-caches.md`.
Confidence: medium.

2.9. **Line 64, "as written" and walk.** "As written" is undefined; I read it as
"with each unfixed parameter at its bound". Line 3 implies that walk also
narrows by the expected type, because the rule names no path. But the only
pointer is `compiler.md`, "The checker's gaps", and the core (line 134) gives
walk's rules for unfixed parameters with no narrowing. Confidence: low-medium.

2.10. **Line 38, "An `override` in a trait also overrides in every type below
it."** It reads two ways:

- the override is inherited, which is trivial;
- the overridden declaration stays suppressed even in a type below that
  inherits it again by another path (a diamond).

The two readings call for different code. Confidence: low-medium.

2.11. **Line 17, the P-152 example.** The key step is left out. The tuples
exclude because, for distinct `T`, the `Box` positions share no value, and for
equal `T`, `P` excludes `Q`. A reader may take `P[\T\] excludes { Q[\T\] }`
alone as the reason, and drop the `Box` parameter. Under walk the premise fails
in any case (R-416). Confidence: low.

2.12. **Line 83 vs. lines 26-30: the Meet Rule for a number type.** The Numbers
section says to declare one's own number type below `Number`. It does not say
that such a type with its own `+` needs `excludes { HasRank }` (line 29), and
neither path reliably refuses the omission (R-342, R-918). A worker who writes a
number type from the Numbers section alone misses it. Repair: add a
cross-reference at line 83 or line 93. Confidence: medium.

2.13. **Line 117, R-1008: no remedy.** The defect is stated, but the way round
it is not. Writing a static argument is implied, but its syntax is not shown.
Binding the result to a typed local follows from walk's rule, but is not said.
Confidence: medium-low (incomplete rather than wrong).

2.14. **Line 93, a coercion's static arguments.** They "convert as a numeral
does where it stands … and [are] a `ZZ` where nothing fixes a type". A numeral
where nothing fixes a type is a `ZZ32` (line 91), so the two halves of the
sentence pull apart. Confidence: low.

2.15. **Line 66, "compared by their written form".** The text then folds
`2 3` to `6`, so "written form" is not literal. The example rescues it.
Confidence: low.

2.16. **Line 73, size conditions.** "Checked wherever its sizes are numerals
once the static arguments are known" does not say who checks: the checker at
the call, or both paths at run time. Confidence: low.

2.17. **Line 83, `QQ`.** "No type can extend one of these value objects", but
`QQ` is a trait, so whether a program may extend `QQ` is left open.
Confidence: low.

2.18. **Line 119, `BIG MAX` on an empty generator.** "`BIG MAX` over a
generator still answers `R`" leaves the empty generator unstated. Confidence:
low.

2.19. **Line 85: `typecase` rules under Numbers.** The rules for any-value arms
and tuple arms are general, but they sit under the team's number names. A
worker looking up `typecase` will not find them there. Confidence: low
(placement).

2.20. **Terms the core does not give.** Most are defined where they are used:
Working Draft, declared domain, Meet Rule, Silent defect, self-typed, indexed
type, `HasRank`, `AnyIntegral`, conditional extension, promotion, low-bits
function, `SEQV` and `EQV`. These are not defined:

- `comprises` listing only `...` (line 44);
- "object expression" (line 123);
- `typecase` (line 85);
- `MINMAX` (line 95);
- `Maybe[\R\]` (line 119);
- "meet" and "met with" (line 42). The core uses "meet" undefined too, though
  the orientation glosses it as intersection;
- "the place" (line 117). It is defined by the list at line 89, which is not
  cross-referenced.

Each is low.

## 3. Repair history, and detail that changes no action

3.1. **No repair history found.** No passage tells how a rule came to be, or
what was fixed when. "Ledger R-14 records this, so file no row for it"
(line 87) is record-keeping that changes an action (no duplicate row), so it
stays.

3.2. **Line 95: the fold's bounds for powers and `CHOOSE`.** These are
"exponent at most 4096 … times the base's bits at most 65536", and "`min(k,
n - k)` at most 4096 and `n` … at most 64 bits". They change no action in
ordinary work, and the useful action ("A test of run-time arithmetic needs a
variable operand") is stated anyway. Move them to the fold's detail in a part.
Medium.

3.3. **Line 123: the per-path account of untyped parameters.** It lists walk's
`Any` for functions, the abstract method's type in an object's method, the
checker's refusal for object expressions, and walk's `Any` in a trait's method.
Beyond "Write every parameter type", it serves only diagnosis. Keep the rule,
the load message, R-405 and the return-type sentence. Move the rest to
`interpreter.md` and `compiler.md`. Medium.

3.4. **Line 19: "If another rule also refuses the function, walk gives that
rule's message."** It prevents only a search for the wrong message. Low.

3.5. **Line 85: the R-1418 sentence.** It says a mixed bare-name tuple arm
passes the checks and fails later. The sentence before it already requires a
type on every element, so this adds only where the failure shows. Low.

3.6. **Line 117: "Under walk, a field and an assignment overflow in the same
way, and a top-level variable stops the load."** This follows from walk's rule
stated just before it. Low.

3.7. **Line 119: "Walk refuses at load … and a generic one fails at its first
join."** This is diagnosis only. The action is to declare `simpleJoin` at `R`.
Low.

3.8. **Line 87: "Both lie below `Numeral`, a sibling of the number types."**
No action turns on it. Low.

3.9. **Repeats of the core.** These change no action for a reader of the core:

- line 15, "The most specific declaration runs": only the point about
  declaration order is new beyond the core's line 131;
- line 83, "flat siblings": the core's line 135;
- line 117, walk's reduction typing: the core's line 134.

They are harmless if the orientation must stand alone. Low.
