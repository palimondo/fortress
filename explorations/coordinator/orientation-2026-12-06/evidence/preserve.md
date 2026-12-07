<!-- The orientation workflow's preservation check for the consolidation of 2026-12-06: each row of disposition.md checked against orientation.md and the destination it names; the failures, with the old passage, the new one or its absence, and the consequence for a worker; the count of rows checked. -->

# Preservation check, consolidation of 2026-12-06

Old: `.claude/skills/fortress-repo/references/revival-changes.md`, unchanged from `561998490` to `30dd12420` (HEAD); "old L" is its line. New: `orientation.md` in this folder; "new L" is its line. Destinations were opened at HEAD: `SKILL.md`, `interpreter.md`, `compiler.md`, `library.md`, `specification.md`, `tests-writing.md`, `exploring.md`, the gap ledger, `FACTS.md` and `POSITIONS.md`. Moves (M1 to M17) and core edits (C1 to C4) are checked in `disposition.md`'s text and their places in the named parts, as `outline.md`, "For the workflow's checks", says.

## Failures

Ordered by consequence, the larger first.

### 1. E22(a), E21(j): a folded constant's way into a program's own type is lost, and the new text says the opposite

- Old L101: "Any other result is one exact constant, which converts as a numeral does at one of the eight number types, or takes its default. … Except for a negated numeral, as `-3` above, a program's own type takes the constant only through a coercion from its default type, since coercions do not chain (P-174). So `h: Half = 10/20` needs `coerce(q: QQ)`; a numeral coercion is not enough."
- New L74: "Any other result is one exact constant that converts as a numeral." New L72: "A program's own number type takes a numeral only through a numeral coercion … Coercions do not chain, so a coercion from `ZZ32` … never takes a numeral." The outline's sentence for 4.4, "A folded constant reaches the type only through a coercion from its default type", is absent. M13 carries the `Half` example to `library.md` and says "outline 4.4 gives the rule", but the rule is in no text.
- Source: P-174, "any other expression of numerals alone folds first (P-173) and reaches such a type only through its coercion from the folded value's type, such as `QQ` for `1/2`, since coercions do not chain."
- Consequence: a worker who reads "converts as a numeral" beside "takes a numeral only through a numeral coercion" gives a type like `Half` or `Byte` only a numeral coercion and expects `h: Half = 10/20` or `b: Byte = 2 + 3` to bind. Both are refused.

### 2. E21(j): what a numeral coercion's static argument is where nothing fixes a type

- Old L99: "Such a static argument is a `ZZ` only where nothing fixes a type (P-174, P-173, P-40)."
- New L72: "The static arguments are naturals of any size, each converting where it stands." The `ZZ` case is absent here and in M13. The outline's 4.4 keeps it.
- Source: P-174, "where nothing fixes a type, it is an exact integer, `ZZ`."
- Consequence: `SKILL.md`, "Static parameters", says that a `nat` parameter used as a value is a `ZZ32` and that "a numeral coercion's static parameters follow their own rule: `references/revival-changes.md`, 'Numbers'". The new section does not give that rule's default case, so a worker falls back on `ZZ32` and writes a coercion body that overflows or is refused for a numeral above 2^31.

### 3. E21(f): the narrowest default for numerals alone

- Old L97: "A type parameter that numerals alone fix takes the narrowest default that holds them all."
- New: absent. Disposition E21(f) sends it to [O 4.3], but neither the outline's 4.3 nor the text has it.
- Source: P-173, "A type parameter that several numerals fix takes the narrowest default that holds every value, an `RR64` where any has a radix point".
- Consequence: a worker who meets `f[\T\](a: T, b: T)` with `f(1, 3000000000)` or `f(1, 2.5)` has no rule for `T`. Promotion (new L76) speaks of arguments that coerce, not of numerals at their defaults, so the worker must guess.

### 4. E22(a): which operators the fold covers, and its exponent limit

- Old L101: "The fold covers the arithmetic operators, `^` up to the exponent 4096, `MIN`, `MAX`, the comparisons, and `DIV`, `REM`, `MOD`, `GCD`, `LCM`, `CHOOSE` and `MINMAX` over integers."
- New L74 lists only what the fold leaves alone, then says "Any other result is one exact constant". The list of covered operators and the 4096 limit are absent. The outline's 4.5 says "State the operators it covers and those it leaves".
- Consequence: the new text claims more than its source. A worker reads `2^5000`, or a function call on numerals, as folded exactly before the checker, and so misjudges what the checker and the run see. The variable-operand advice stays, so tests are safe; reasoning about a constant expression is not.

### 5. E4(a): walk's load check also refuses valid programs

- Old L17: "**Walk's load check is not the verdict of these rules.** It refuses some valid pairs and loads some invalid ones, and the checker differs from it on others. Before you change code to pass walk's check, or take its acceptance as proof, find the case in `interpreter.md`, 'What walk checks': a case that cites a ledger row is a departure of walk."
- New L7: "A program that one path accepts is not proven valid (`interpreter.md`, 'What walk checks'; `compiler.md`, 'The checker's gaps')." Only the acceptance half is kept. The outline's 0.3 keeps both halves: "its load check refuses some valid programs and loads some invalid ones".
- Consequence: a worker whose valid library edit walk refuses at load is no longer told to look the case up before changing the code. Rows R-999, R-1221, R-779, R-780, R-539 and R-787 are such refusals. The worker rewrites valid code to pass walk: the mistake that the outline's 0.3 names.

### 6. E16(c), E0c(b): the F-255 silent defect has no citation, and the opening says that every defect has a row

- Old L81: "The checker reads an `extends` entry with any other `where` clause as unconditional, without a message." Old L7: "A departure that cites a FACTS entry (F-N) in place of a row is known too: test it as one that cites a row, and cite the entry."
- New L58: "**Silent defects:** the checker reads an `extends` entry under any other `where` clause as unconditional." It cites nothing. The outline's 3.1 gives "(F-255; no ledger row)". New L7: "the path has a defect with a ledger row, not a rule (P-180)". Disposition E0c(b) drops the F-N legend as [HIST] because "no departure by F-N remains", but this departure remains (flag F1).
- Consequence: a worker who meets the behaviour expects a ledger row and finds none, and finds no FACTS entry cited. They may record it as a new gap, or not know how to test it. The guidance for testing an F-N departure is gone with the legend.

### 7. E20(b), E0c(a): a contested row is presented as a settled defect

- Old L7: "A sentence that cites a ledger row (R-N) states a behaviour that is not settled: a known departure from a rule, or a case that the rules do not decide yet. Either can change." Old L91 states R-1064's behaviour without calling it a defect.
- New L7: "A line that opens 'Silent defect' names a defect". New L64: "**Silent defect (R-1064):** in a tuple arm, an undefined name binds any element". The opening no longer has the case that the rules do not decide.
- Source: R-1064 is `CONTESTED`. Its notes: "Unsettled: the grammar makes `(TypeList)` types, the note defers patterns to a proposal (`typecase.tex:15`), and no decision covers the form", and the form is "the team's binding form, which `compiler_tests/Compiled7.PatternMatching.a.fss` uses". The outline's "Decisions" says "the lines state today's effect only".
- Consequence: under P-180, a rung fixes the open rows that cite the files it edits and need no decision. A worker who edits the disambiguator takes R-1064 as a defect to fix, and removes the team's binding form without the decision that the row says is missing.

### 8. E1(a): the contrast with Java is false, and the heading changes P-45's wording

- Old L11: "**Overloads may differ in their static parameters (P-45).** … The Working Draft forbids such pairs."
- New L13: "**Overloads may differ only in their static parameters (P-45).** An example is `ident[\T extends Shape\](x: T): T` beside `ident[\T extends Round\](x: T): T`, which Java and the Working Draft refuse."
- Source: neither P-45, `sources.md` nor the old text mentions Java. Java accepts the pair: compiled with this container's `javac` and run in this check (`Shape`, `Round extends Shape`, two static `ident` with those bounds), it printed `Shape` and `Round`, since the erasures differ. "May differ only in" reads as a restriction (overloads may differ in nothing else), where P-45's title is "may differ in their static parameters".
- Consequence: a reader who knows Java finds the orientation's first contrast wrong and trusts the others less. A cold reader may take the heading as a limit on overloading.

### 9. E5(a): a fact of the tree is presented as a curator's decision

- Old L19: "**Two functional methods with equivalent parameter types are duplicates, wherever `self` stands.**" Old L22 cites P-149 only for the inherited abstract method with a sibling's body.
- New L15: "**Two functional methods with equivalent parameter types are duplicates, wherever `self` stands (P-149).**"
- Source: P-149 covers the object that inherits an abstract method and a sibling's body, and the trait that declares one method both abstract and with a body. It says nothing about the position of `self`. The rule is a fact of the tree (F-80: "compared without the `self` parameter"; F-223).
- Consequence: new L3 says that a sentence naming P-N "states a decision of the curator". A worker cites P-149 as the decision for the duplicates rule, and treats a question about it as closed.

### 10. E21(a): the numeral type's `m` and `v` lose their exact meaning

- Old L93: "`n` the digit count, `m` the count of digits after the point, `r` the radix, and `v` the digits read as one integer in that radix, so `3.125` is a `RadixPointNumeral[\4, 3, 10, 3125\]`."
- New L66: "`n` is the digit count, `m` the digits after the point, `r` the radix, and `v` the digits read as one integer." The example and "in that radix" are cut.
- Source: P-174 has the same short wording but keeps the `3.125` example, which settles it.
- Consequence: with no example, "`m` the digits after the point" reads as the digits themselves (125 for `3.125`), not their count (3). A worker who writes a radix-point coercion, or a `where` bound on `m`, gets it wrong.

### 11. E28(a): every `ZZ64` operand must be converted

- Old L116: "For a float, make one operand a float, as `(1.0 s) / n` for `ZZ32` values `s` and `n`. No coercion carries a `ZZ64` into `RR64`, so convert each `ZZ64` operand with the getter `asRR64`, as `s.asRR64 / n.asRR64`."
- New L90: "For a float, make one operand a float, as `(1.0 s) / n`, or convert a `ZZ64` with `asRR64`." The condition "for `ZZ32` values" and the word "each" are dropped, and "or" offers the two as alternatives.
- Consequence: a worker writes `(1.0 s) / n`, or converts one operand only, where `n` is a `ZZ64`, and the call is refused. It fails loudly, so the cost is a wasted compile.

### 12. E10(a): the second self-typed condition loses its static argument

- Old L39: "or by a self-typed trait `U[\X\]` that `T` extends, as `trait T[\X extends U[\X\]\] extends U[\X\]`."
- New L35: "or by a self-typed trait that `T` extends." The bound's argument `X` is gone.
- Consequence: a worker counts `T[\X extends U[\ZZ32\]\]` as self-typed, and expects `self` in `T` to be typed as `T[\X\] & X`. This is rare.

### 13. E13(a): `≢` and the type error on other values

- Old L57: "The interpreter's library declares it and its negation `≢` (`NEQV`) for booleans only, so on other values each is a type error."
- New L48: "`≡` (`EQV`) is logical equivalence on booleans only." `≢`, `NEQV` and the type error are absent. The disposition sends "`≡` and `≢` on booleans only" to [O 2.5], and the outline's 2.5 keeps "a type error elsewhere".
- Consequence: a worker writes `a ≢ b` as "not strictly equivalent" on non-booleans, and gets a type error. It fails loudly.

### 14. E19(a): both paths' messages for a number subtype

- Old L89: "Walk refuses it at load: 'Attempt to extend object type ZZ32'. The compiled checker refuses it: 'Invalid type in extends clause: ZZ32'." Also "Such a type runs on both paths."
- New L62: "Both paths refuse `object Mine extends ZZ32`." No message is given. Disposition E19(a) sends the messages to [O 4.1].
- Consequence: a worker who meets either message cannot search for it in the skill.

### 15. E20(a): an undefined name in an arm that is not a tuple is refused

- Old L91: "A `typecase` arm at such a name, or at any name that names no type in scope, gets the same message. Write an arm over every value as `x: Any =>`: the team's `x =>` reads `x` as a type, and is refused."
- New L64: "Write a `typecase` arm over every value as `x: Any =>`: the team's `x =>` reads `x` as a type." The first sentence, and "and is refused", are absent. The outline's 4.2 keeps the first sentence.
- Consequence: the silent line that follows (R-1064, tuple arms) loses its contrast. A worker cannot tell from the text that a plain arm at an undefined name stops with "is undefined" while a tuple arm silently binds.

### 16. E26(a): generic code over `Number` can call nothing at all

- Old L112: "Generic code over `T extends Number` can call on a `T` no method or operator that the number types declare, this conversion among them."
- New L86: "Generic code over `T extends Number` can call no method or operator on a `T`". This says more than its source: the library's `=` over `Any`, which new L86 itself goes on to use, and `Any`'s own members remain callable.
- Consequence: small. A worker avoids `=` in generic numeric code, or misreads the same paragraph's `SEQV` sentence.

### 17. E30: `BIG MAX` over a generator still answers `R`

- Old L130: "`BIG MAX` over a generator still answers `R`."
- New L96: absent. The outline's 5.2 keeps it.
- Consequence: after "lifts its elements to `Maybe[\R\]`", a worker unwraps the result of `BIG MAX` as a `Maybe` and is refused.

### 18. E29(c): the R-1008 line drops its reduction scope

- Old L122: "**Where a reduction's bound names its parameter, as for `SUM`, `PROD`, `BIG MAX` and `BIG MIN`, … Without it, the checker takes the reduction's expected type …"
- New L94: "Without a written static argument, the checker takes the expected type of its place (`library.md`)." It now holds for every clause form. A reduction whose bound does not name its parameter takes its bound (M15, `library.md`).
- Consequence: small, since `library.md` will state the other case. The orientation's sentence is false for such a reduction.

## Rows that hold

Every other part reaches its destination with its conditions.

- **[AREA] places** were all found at HEAD, at the place the table names:
  - `SKILL.md`: "When to explore", third bullet; "Static parameters", its bound, `OPEN` and `ZZ32` sentences; "The phases", step 5.
  - `specification.md`: the opening list, and "Changing the text", item 1, second bullet.
  - `tests-writing.md`: "How a defect is recorded", items 2 and 3; the variable-operand bullet.
  - `exploring.md`: "The procedure", step 1.
  - `interpreter.md`: R-416, R-806, R-893, the `comprises` extender bullet, the P-147 cover bullet with its limits, walk's departures from "Numbers" (R-962, R-1016, R-387), and "Walk chooses a coercion by the value at run time".
  - `compiler.md`: the prelude's second paragraph with P-37; the "Overloads:", "Inheritance:", Return Type Rule, `where`-constraint and `comprises` bullets; the contract paragraph ("emits nothing for the clause", R-867, R-1106); the numerals and `typecase` traps (R-962, R-442, R-1064).
  - `library.md`: the `SUM` bullet (R-716, R-436).
- **[MOVE] places:** each of the 16 moves' anchor paragraphs and bullets exists. Each move's text keeps its old sentences' conditions, except that M13 drops "so a type without `-` refuses it" and "a numeral coercion is not enough". Failure 1 covers both.
- **[ROW] parts:** all 24 named rows are open at HEAD: 20 `NEGATIVE-VERIFIED`, R-999 and R-1221 `NEGATIVE-BOUNDED`, and R-663 and R-729 `CONTESTED`. Their claims or notes hold the dropped behaviour, with two exceptions:
  - R-416 does not hold walk's running of such a type. F-44 holds it instead (flag F2).
  - R-675 does not hold "stops on a negative exponent with a Java exception". Its notes give a `NumberFormatException` for an uncomputable power. This is minor.
- **[HIST], [CORE] and the item not carried:** E13(c) is history. E0c(b) is history, but see failure 6. C1 to C4 are well placed. E18(b) is correctly not carried: F-129 holds that a size that `reflect` makes runs compiled.
- **New claims checked against their sources and found supported:**
  - P-26, "later decision wins".
  - P-74, "converts implicitly only where the conversion is exact". The interpreter's library declares no inexact coercion.
  - P-180's reading of path differences.
  - P-146 and R-893, "walk does not".
  - F-44, walk's running of a type with two instantiations.
- **Cuts that the writer reported, and the dropped "three forms" framing of E0a:** no rule is lost by them, except the `3.125` example (failure 10).
- **D1 stays open:** new L52 to L58 neither says nor denies a fourth form, as the outline asks.

## Count

37 rows checked (E0a, E0b, E0c, E1 to E33, E-cf), 130 parts, 16 moves and 4 core edits. 18 failures: 4 of rules or conditions with a wrong or missing result (1 to 4), 5 of scope or source (5 to 9), and 9 smaller losses (10 to 18).
