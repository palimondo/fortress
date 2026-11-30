<!-- Where each correction of a default that the review of 2026-11-30 (`orientation-growth-2026-11-30.md`) found serving one area would go in the `fortress-repo` skill's area parts, passage by passage: the receiving section and its words, what that part already says, whether its readers are the ones who need it, conflicts, a verdict, and the totals. -->

# Placing the orientation's area-specific corrections, passage by passage

Read on `main` at `78368af01` (2026-11-30, 21:40 UTC). The skill's parts last changed at `1959157fb`. Paths below are under `.claude/skills/fortress-repo/` unless they start with `explorations/`, `Library/` or `ProjectFortress/`. "L" is a line of `references/revival-changes.md` (the orientation) today; `interpreter.md:61` is a line of that part. I changed no skill text and no code. I ran two programs under walk, in scratch.

## In short

Measured, in characters (Python's `len`, as the review counted):

- The passages: 9,564, the corrections of defaults in the review's list of lines (section 5).
- Already in an area part or in `SKILL.md`, so a deletion: 1,534.
- Would move: 7,001.
- Stay in the orientation: 1,029 (two passages, L11 and L105).
- Leave the skill: 0. None of these passages is false today, and none teaches a defect. One overstates walk's half for symbolic operators (L22, item 3).
- Growth of the parts, before any merging: `library.md` +3,935 (from 10,269), `interpreter.md` +1,714 (from 25,450), `compiler.md` +1,352 (from 46,078). `specification.md` and `tests-writing.md`: none.
- The orientation would go from 34,495 to about 25,960 characters by this move alone.

Judged:

1. **The trap sections do not fit these passages.** `compiler.md`, "Traps of the compiled path", and walk's departure lists in `interpreter.md` hold defects and their workarounds. Every passage here is a rule, not a defect. The trap sections are the home of the orientation's departures (the review's kind b), and 12 of its cited rows are already there (below).
2. **Five passages are already in an area part, wholly or nearly.** The P-157 sentences of L13 are `compiler.md:172` word for word. L34 is `interpreter.md:88`. L78 and L79 are `compiler.md:176` and `:184`. L99's first two sentences are `interpreter.md:29`. L103's first sentence is `interpreter.md:22`. Smaller overlaps sit in L50, L122, L19 to L22 and L30.
3. **Many "one area" passages serve two areas.** A rule of the overloading checks (L13, L19 to L22, L30) is needed by walk's check and by the checker. I place each in the part that reaches more of its readers, with a pointer from the other.
4. **`library.md` would take most of it**, +3,935, about 38 %. `SKILL.md` already routes the number types' details, the algebra and the reductions there (`SKILL.md:134`, `:135`). Most of it is how to write Fortress for a library author, not how the library's code works.
5. **`compiler.md` has no section for the checker's own rules.** Four passages (L43, L74, L76, L83) would go into "The checker's gaps". Most of its bullets already open with the rule they fall short of, so they fit its bullets' form, not its heading.
6. **One receiving sentence is false today.** `library.md:23` says that `ZZ64` converts into `RR64` "by `asFloat`". No library file declares `asFloat` since `dad1b1c96`. L103's move would merge into that sentence, so it must be corrected first.

## How I placed them

- **The list.** The review lists the passages by line (section 5): L11, L13, L19 to L22, L30, L34, L36 to L43, L50, L55, L74, L76 to L79, L83, L99, L103, L105, L122, L124, L136. I took each line's sentences of kind (a), by the review's counts in section 2. My split gives 9,564 against its about 9,600: I leave L99's "Each run of that place reuses it (P-176)" with the sentence before it, which the review counts as kind (f). The rest of each paragraph (kinds b to f) is named in each item, because a move leaves it behind.
- **The readers.** `SKILL.md:191` to `:197` say which tasks load which part. `SKILL.md:204`: "a fix of walk needs ... `interpreter.md`, `tests-writing.md` ... An edit of the library needs the same parts and `library.md`." So a library editor reads `interpreter.md` and `library.md`, but not `compiler.md`. A fix of the checker, the code generator or the runtime reads `compiler.md`. Every task that edits code reads `tests-writing.md`.
- **Stays** only where every worker who writes Fortress meets the rule, whatever the area.
- **The check against the tree.** For each passage I found the gated test, the code or the record entry that holds it. Where no gated test held a walk claim, I ran a probe under walk. A passage of kind (a) teaches a rule, so the team-intent check of a defect applied to none. The one limit among them, L83's exponent 4096, is revival code that follows from the kinds (item 12).

## The passages

### 1. L11: overloads may differ in their static parameters

- **Passage** (L11, 586 characters):
  > **Overloads may differ in their static parameters (P-45).** An example is `ident[\T extends Shape\](x: T): T` beside `ident[\T extends Round\](x: T): T`. The Working Draft forbids such pairs. A declaration's declared domain is the set of argument types that its declared parameter types accept at some instance within its bounds: every `Shape` for the first `ident`. The checker applies the overloading rules of `SKILL.md` to declared domains. The more specific declaration's return type must be a subtype of the other's at every instance that the argument types allow, not at one only.
- **Goes to:** nowhere; it stays. If it moved, its place would be `interpreter.md`, "What walk checks" (heading at `:53`), which uses its term.
- **Around that place:**
  - `interpreter.md:61`:
    > For every pair of functions of which at least one is generic, it checks the overloading rules of `SKILL.md`, "Fortress as a language", on their declared domains (`revival-changes.md`, "Dispatch and overloading"): the No Duplicates Rule, the Meet Rule and the Return Type Rule. So it refuses two whose declared domains are equal.
- **Already there:** In part. `SKILL.md:130` states the Return Type Rule, but not "at every instance". `interpreter.md:61` uses the term "declared domain" and points here for it.
- **Fit:** P-45 departs from the Working Draft, and every writer of overloads meets it: a library edit (regression quiz, question 3), a test, the model. Its term "declared domain" is used by `interpreter.md:61`, `:68` and `:75`, and by the orientation's own L15. `compiler.md:172` and `:173` speak of domains too. No area part defines the term, and no one part reaches all its readers.
- **Conflicts:** none.
- **Checked:** `ProjectFortress/compiler_tests/XXXOverloadReturnEveryInstance.test` pins the checker's refusal at the instance `T = Circle`: "the return type of Round->Round @". P-45 (`POSITIONS.md:44`). The example's shape, two generic declarations with different bounds, compiles, but the compiled run dies (row 537, `NEGATIVE-VERIFIED`, `compiler_tests/XXXOverloadTwoGenericBare.test`). No part of the skill cites row 537.
- **Verdict:** **stays.** Every writer of overloads needs the rule, and three parts use its term.

### 2. L13: exclusion read over the whole tuple

- **Passage, the rule** (L13, 761 characters):
  > **Where a declaration has static parameters, exclusion is read over the whole tuple of parameter types (P-152).** By the exclusion rule, a value has at most one instance of a given generic type. So where both declarations name the same generic type at a position, a value of both domains makes the two static arguments equal. The domains exclude where these equalities cannot hold together, or where some position excludes at the instance that they force. So `o[\T\](x: P[\T\], b: Box[\T\])` beside `o[\T\](x: Q[\T\], b: Box[\T\])`, with `P[\T\] excludes { Q[\T\] }`, is valid. Both paths refuse a pair whose exclusion needs a static parameter that the equalities leave free, as `o[\T, U\](x: Q[\U\], b: Box[\T\])` beside the first `o`: nothing ties `U` to `T`.
- **Passage, the bounds (P-157)** (L13, 332 characters):
  > In its test of whether two domains exclude each other, the checker puts the meet of a static parameter's declared bounds in the parameter's place where the parameter is a whole parameter type, an element of a tuple or a member of an intersection or union (P-157). Inside a static argument, as `T` in `Box[\T\]`, the parameter stays.
- **Goes to:** the rule to `interpreter.md`, "What walk checks" (heading at `:53`), merged into the sentence at `:67`. `compiler.md:172` then points there. The P-157 sentences are already in `compiler.md`.
- **Around it:**
  - `interpreter.md:67`:
    > Where it reads exclusion over the whole tuple of parameter types, at the instance that the equalities force, it reads two parameter types that still mention a static parameter as excluding only where no instances of the two can meet. Walk departs from the rules in these cases:
  - `compiler.md:172`:
    > Overloads: in its test of whether two domains exclude each other, the checker puts the meet of a static parameter's declared bounds in the parameter's place where the parameter is a whole parameter type, an element of a tuple or a member of an intersection or union (P-157). Inside a static argument, as `T` in `Box[\T\]`, the parameter stays.
- **Already there:** The P-157 sentences are `compiler.md:172`, word for word (a string comparison of the two). For the rule, `interpreter.md:67` states walk's half: it reads exclusion over the whole tuple "at the instance that the equalities force". It does not say what the equalities are.
- **Fit:** Three readers act on the rule: a fix of walk's load check, a fix of the checker's overloading check, and a library edit that adds a generic overload. `interpreter.md` reaches the first and the third; a checker fix reads `compiler.md`. `interpreter.md:61` already states both paths' rules inside walk's section, so a both-paths rule there has precedent. The checker's reader reaches it through `compiler.md:172`, which keeps the P-157 half.
- **Conflicts:** none. `compiler.md:172`'s `tint` case (row 786) is where the bounds reading splits the paths, not a contradiction.
- **Checked:** `compiler_tests/GenericPairExcludesTogether.test` (compile, link, run, PASS) holds the valid `o` pair. `compiler_tests/XXXGenericPairFreeArgument.test` pins the checker's refusal of the free pair: "Invalid overloading of o". `tests/GenericPairExcludesTogetherWalk.fss` and `tests/GenericPairFreeArgumentWalk.test` hold walk's. P-152 (`POSITIONS.md:66`), P-157 (`:70`).
- **Verdict:** **the P-157 sentences: already there, delete. The rule: move**, merged into `interpreter.md:67`, with a pointer from `compiler.md:172`.

### 3. L19 to L22: duplicates, and a body inherited from a sibling trait

- **Passage** (L19 to L22, 504 characters):
  > **Two functional methods with equivalent parameter types are duplicates, wherever `self` stands.** So the checker refuses `f(self, y: S)` beside `f(x: S, self)` in a trait `S`. Abstract declarations count:
  > both paths refuse an abstract and a concrete method with the same parameter types in one trait;
  > both paths refuse an object that inherits an abstract functional method from one trait and its body from another, unless the object declares the method itself (P-149). The Scala language accepts it.
- **Goes to:** `interpreter.md`, "What walk checks" (heading at `:53`). The duplicate rule merges into `:61` after "So it refuses two whose declared domains are equal." The inherited body (P-149) merges into `:84`.
- **Around it:**
  - `interpreter.md:61`:
    > For every pair of functions of which at least one is generic, it checks the overloading rules of `SKILL.md`, "Fortress as a language", on their declared domains (`revival-changes.md`, "Dispatch and overloading"): the No Duplicates Rule, the Meet Rule and the Return Type Rule. So it refuses two whose declared domains are equal. The message names the rule: "fails because their parameter lists have the same types", "fails the Return Type Rule" or "fails the Meet Rule".
  - `interpreter.md:84`:
    > two functional methods that break the Meet Rule for Functional Methods in a type that provides both, where their name is an identifier or an operator named by a word, as `MAX`.
- **Already there:** For walk, in substance. `:61` says that walk refuses two declarations whose declared domains are equal. My two probes show that this covers both shapes of the passage (below). `:84` is the inherited-body case: P-149 says "Walk already refuses it at load, by the Meet Rule for Functional Methods". Not there: that `self`'s position does not matter, that abstract declarations count, that the checker refuses too, and that Scala accepts the mixin.
- **Fit:** The reader who would declare these is a library editor, who loads `interpreter.md` beside `library.md`. A walk fixer reads the same section. The checker already refuses both shapes, so a checker fixer needs no correction. Second choice: `library.md`, "Designing a change", after `:34` and `:35` (dotted and functional methods); it reaches library editors only.
- **Conflicts:** `interpreter.md:77` says that walk loads two functional symbolic operators that break the Meet Rule for Functional Methods (row 611). `:84` limits walk's refusal to an identifier or an operator named by a word. So L22's "both paths refuse" holds under walk only for such names. The merged text must keep `:84`'s limit.
- **Checked:**
  - Compiled: `compiler_tests/XXXNoDuplicatesRuleSelfPositions.test` and `XXXNoDuplicatesRuleAbstractSelfPositions.test` ("There are multiple declarations of f"), `XXXNoDuplicatesRuleAbstract.test`, and `XXXFunctionalMethodMeetAbstractSibling.test` ("Invalid overloading of pick in").
  - Walk: no gated test holds an abstract and a concrete method in one trait, or the two places of `self`. I ran two probes, `bin/fortress P.fss` on this tree. Probe 1 is a trait `S` with `f(self, y: ZZ32): ZZ32` and `f(self, y: ZZ32): ZZ32 = 2`. Probe 2 is a trait `S` with `f(self, y: S): ZZ32 = 1` and `f(x: S, self): ZZ32 = 2`. Walk refused each at load: "fails because their parameter lists have the same types".
- **Verdict:** **move**, merged into `interpreter.md:61` and `:84`. About half of it is already there.

### 4. L30: a `comprises` clause speaks of values

- **Passage** (L30, 449 characters):
  > **A `comprises` clause speaks of values (P-60).** Every value of the trait that declares it is a value of a listed type. So a generic trait need not be listed if every type below it is below a listed type, as `Integral[\I\]` below `AnyIntegral`. A Java `permits` list names each direct subtype; this clause need not. So where the Meet Rule asks for a declaration at the meet of two overloads, several declarations that together cover the meet serve.
- **Goes to:** `interpreter.md`, "What walk checks" (heading at `:53`), merged into `:61`'s second sentence.
- **Around it:**
  - `interpreter.md:61`:
    > two declarations of one name that its parameter-by-parameter check cannot order. It accepts them if `comprises` clauses cover the overlap. For every pair of functions of which at least one is generic, it checks the overloading rules of `SKILL.md`, "Fortress as a language", on their declared domains (`revival-changes.md`, "Dispatch and overloading"): the No Duplicates Rule, the Meet Rule and the Return Type Rule.
  - `interpreter.md:88`:
    > Bodies define it if they are at or below its parameter types and together cover them, with `comprises` clauses read.
- **Already there:** In part. `:61` says that walk accepts two declarations "if `comprises` clauses cover the overlap". `:88` reads `comprises` clauses for covers. Neither says what a clause means: that it speaks of values, so a generic trait below it need not be listed.
- **Fit:** Readers: a library editor who writes or relies on a closed trait (`AnyIntegral`, `AnyList`), and the fixers of walk's and the checker's Meet Rule. `interpreter.md` reaches the first two. P-60 also underlies the covers of L34, which are already at `:88`, so the two would sit together.
- **Conflicts:** none.
- **Checked:** `Library/FortressLibrary.fsi:468`: `trait AnyIntegral extends { Number } comprises { ZZ, ZZ64, ZZ32, NN64, NN32 }`. `:473`: `Integral[\I extends Integral[\I\]\]` extends `AnyIntegral` and is not listed, as the passage says. P-60 (`POSITIONS.md:59`).
- **Rest of the paragraph:** "At load, walk checks extenders only against the clauses of the program's main component (row 551)." This is already `interpreter.md:86`.
- **Verdict:** **move**, merged into `interpreter.md:61`.

### 5. L34: bodies that together cover an inherited abstract method

- **Passage** (L34, 302 characters):
  > **An object defines an inherited abstract method by bodies that together cover its parameter types (P-147).** It needs one body at those types, or several narrower bodies that cover them, with `comprises` clauses read. Walk refuses at load an object without static parameters that leaves one uncovered.
- **Goes to:** `interpreter.md`, "What walk checks" (heading at `:53`), `:88`, which already says it.
- **Around it:**
  - `interpreter.md:88`:
    > an object or object expression without static parameters that inherits an abstract method and does not define it. Bodies define it if they are at or below its parameter types and together cover them, with `comprises` clauses read.
  - `interpreter.md:98`:
    > leaves an inherited abstract method that no bodies cover, covers it only by a body with a static parameter of its own, or covers it by bodies whose cover walk's search cannot settle;
- **Already there:** Wholly, for walk. `:88` states the rule as walk applies it, and walk's refusal of an object without static parameters. `:98` tells a library editor that an uncovered method stops every program. Missing: that this is P-147, and that the checker applies the same rule. That is a few words in `:88`.
- **Fit:** Good. Walk fixers and library editors read `:88`. The checker already applies the rule.
- **Conflicts:** none.
- **Checked:** P-147 (`POSITIONS.md:62`), against `interpreter.md:88` as quoted.
- **Rest of the paragraph:** row 665 (`:88`'s "without static parameters" says it), the pointer to `:88`'s limits, and row 725, which no part holds.
- **Verdict:** **already there: delete**, and add "(P-147), on both paths" to `interpreter.md:88`.

### 6. L36 to L41: self-typed traits

- **Passage** (L36 to L41, 633 characters):
  > **In a self-typed trait the checker types `self` as the trait met with the implementing type.** A trait `T` is self-typed if both conditions hold:
  > `T` has no `comprises` clause, or one that lists only `...`;
  > `T` has a parameter `X` bounded by `T` itself, as `trait T[\X extends T[\X\]\]` (P-146), or by a self-typed trait `U[\X\]` that `T` extends, as `trait T[\X extends U[\X\]\] extends U[\X\]`.
  > In `T`'s bodies, `self` has the intersection type of `T[\X\]` and `X`. So `floor(self): I = self` in `Integral[\I extends Integral[\I\]\]` is valid without a cast. The checker refuses a type that extends `T[\A\]` and is not an `A`.
- **Goes to:** `library.md`, "The curator's decisions on the library" (heading at `:20`), a new bullet after `:26` (the `Index` bound).
- **Around it:**
  - `library.md:26`:
    > An indexed type's index parameter is bounded by `Index` (`revival-changes.md`, "Traits and objects"). `BoundedRange[\I\]` cannot take the bound, because the open range `(:)` stays a range over `Any` (P-56).
  - `library.md:27`:
    > An array's `fill` takes a value, and its `tabulate` a function of the index: `array[\ZZ32\](4).fill(0)`, `array[\ZZ32\](4).tabulate(fn (i:ZZ32):ZZ32 => 10 i)`. The factories that take a function are `tabulatedArray1` to `tabulatedArray3` and `tabulatedVector`.
  - `SKILL.md:134`:
    > The algebra is self-typed traits, such as `AdditiveGroup[\T\]` with `+`, not monoids over an operator parameter. `references/library.md` gives the rest: ranges, wrapping, `SUM`.
- **Already there:** In part. `interpreter.md:74` holds walk's departure: it "does not refuse a type that extends a self-typed trait `T[\A\]` and is not an `A`", and points here for the rule. `compiler.md:173` and `:175` use the term without defining it.
- **Fit:** `SKILL.md:134` already sends the algebra to `library.md`: "The algebra is self-typed traits ... `references/library.md` gives the rest". The library's `Integral`, `AdditiveGroup` and the other algebra traits are self-typed, so the library editor is the main reader. P-146 is a decision on the library: its text gains no self type, and the checker reads `self` so. A checker fixer reaches it from `compiler.md:173` and `:175`, and a walk fixer from `interpreter.md:74`, once their pointers name `library.md`.
- **Conflicts:** none.
- **Checked:** P-146 (`POSITIONS.md:61`). `Library/FortressLibrary.fsi:473` declares `Integral[\I extends Integral[\I\]\]`. F-225: "The checker also takes a parameter bounded by a self-typed trait that the trait extends at that parameter", the passage's second condition.
- **Rest of the paragraph:** L41's history sentence (rows 695, 1050 and 1051, fixed), row 1070's shape and workaround, and row 1052's two sentences, false since that row was fixed (the review, section 3).
- **Verdict:** **move** as is, and repoint `interpreter.md:74`, `compiler.md:173` and `:175`.

### 7. L43: `self` in the checker's overloading rules

- **Passage** (L43, 226 characters):
  > When the checker applies the overloading rules to a method of `T`, `self` has the type `T[\X\]`, except in its test of whether two domains exclude each other. There `self` has the intersection type of `T[\X\]` and `X` (P-157).
- **Goes to:** `compiler.md`, "The checker's gaps" (heading at `:170`), `:172`, merged into its first sentence.
- **Around it:**
  - `compiler.md:172`:
    > Overloads: in its test of whether two domains exclude each other, the checker puts the meet of a static parameter's declared bounds in the parameter's place where the parameter is a whole parameter type, an element of a tuple or a member of an intersection or union (P-157). Inside a static argument, as `T` in `Box[\T\]`, the parameter stays.
- **Already there:** The bounds half of the same exclusion test (P-157) is `:172`. The `self` half is not.
- **Fit:** Exact: the same test of the same checker, from the same POSITIONS entry. The reader is a checker fixer. Walk reads `self` the same way (L43's next sentences; F-318); `interpreter.md` does not say so.
- **Conflicts:** none. `compiler.md:173` holds row 1094, the departure from it.
- **Checked:** P-157 (`POSITIONS.md:70`): "the exclusion test reads a self-typed trait's `self` as `C[\X\] & X`". P-146 (`:61`): "The method signatures keep the plain trait type."
- **Rest of the paragraph:** row 1094's departure and two workarounds (`compiler.md:173` holds the refusal, not the workarounds), the library's array `+` beside `AdditiveGroup`'s, walk's reading of `self`, and row 999's two cases (L45, L46).
- **Verdict:** **move**, merged into `compiler.md:172`.

### 8. L50: what is an `Index`

- **Passage, to move** (L50, 448 characters):
  > Of the integer types, only `ZZ32` extends `Index`, and `Range` excludes `Index`.
  > The Working Draft lets no trait type hold a tuple, but here a tuple whose element types are all `Index` types is an `Index`. So `m[i, j]` passes the pair `(i, j)` as one index. `Index` extends only `Any`, so such a tuple is still no `Object`. The empty tuple `()` is no `Index`. A function over `Index` and one over a tuple of `Index` types do not exclude each other.
- **Passage, already in L97** (L50, 107 characters):
  > A numeral at a parameter of type `Index` takes its default, a `ZZ32`, so `f(3)` is valid for `f(x: Index)`.
- **Goes to:** `library.md`, "The curator's decisions on the library" (heading at `:20`), `:26`, after its first sentence.
- **Around it:**
  - `library.md:26`:
    > An indexed type's index parameter is bounded by `Index` (`revival-changes.md`, "Traits and objects"). `BoundedRange[\I\]` cannot take the bound, because the open range `(:)` stays a range over `Any` (P-56). So its `atMost(n: I): FullRange[\I\]` has the condition `where { I extends Index }`, which each call must meet (`Library/FortressLibrary.fsi`). A type whose static parameter is a range's index type takes the bound too, as `UniformDistribution[\T extends Index\]` over a `FullRange[\T\]` (`Library/Random.fsi`).
- **Already there:** The numeral sentence is in the orientation's own L97, which stays: "Elsewhere includes an untyped binding, `Any`, `Object`, `Number`, `Index` and an unbounded type parameter." Drop it in the move. The rest is in no part; `library.md:26` states only the bound.
- **Fit:** Good for a library editor: `:26` is P-156's bound, and these sentences are the rest of P-156. A program that overloads over `Index` (regression quiz, question 22b) is written by a test writer, who may not load `library.md`.
- **Conflicts:** none.
- **Checked:** `Library/FortressLibrary.fsi:579`: `value object ZZ32 extends { AnyIntegral, Integral[\ZZ32\], Index }`. `ZZ64` (`:649`), `NN64` (`:518`), `ZZ` (`:720`) and `NN32` (`LibraryBuiltin/FortressBuiltin.fsi:123`) do not extend `Index`. `:2334`-`2335`: `Range` `excludes { Number, String, Index }`. `:1383`-`1387`: `trait Index extends Any end`, with a comment that says the tuple rule.
- **Rest of the paragraph:** rows 805 and 806 (L52, L53). Row 806 is already `interpreter.md:76`.
- **Verdict:** **move** to `library.md:26`, without its numeral sentence (already L97).

### 9. L55: which tuples and lists are ordered

- **Passage** (L55, 523 characters):
  > **Pairs and triples are ordered only where each element type extends `StandardPartialOrder`.** This holds for `<`, `<=`, `>`, `>=` and `CMP`. Walk refuses another element type at the call, also where earlier elements decide, as `(1,()) < (2,())`.
  > Where the deciding elements' own comparison is `Unordered`, the answer is `false`, or `Unordered` for `CMP`. The checker orders a `List[\E\]` only where `E extends StandardTotalOrder[\E\]`, so a list of `RR64` has no order there (P-154).
  > A list's `=` stays element by element.
- **Goes to:** `library.md`, "The curator's decisions on the library" (heading at `:20`), a new bullet after `:27`.
- **Around it:**
  - `library.md:26`:
    > An indexed type's index parameter is bounded by `Index` (`revival-changes.md`, "Traits and objects").
  - `library.md:27`:
    > An array's `fill` takes a value, and its `tabulate` a function of the index: `array[\ZZ32\](4).fill(0)`, `array[\ZZ32\](4).tabulate(fn (i:ZZ32):ZZ32 => 10 i)`. The factories that take a function are `tabulatedArray1` to `tabulatedArray3` and `tabulatedVector`.
- **Already there:** no.
- **Fit:** Moderate. P-154 is a decision on the library's `List`, and the order of pairs and triples is the library's own declarations. The library editor is a reader. But a test or the model that compares tuples is written by any worker, who would not see it. The default it corrects, Python's order on any tuple, is common; the case is rare in this tree's work.
- **Conflicts:** none.
- **Checked:** `Library/FortressLibrary.fsi:2816`-`2826` declare `<`, `<=`, `>`, `>=` and `CMP` on pairs and triples, each element bounded by `StandardPartialOrder`. `Library/List.fsi:69`-`70`: `LexicographicOrder[\List[\E\],E\] where { E extends StandardTotalOrder[\E\] }`. `tests/TupleOrderUnitRefused.fss` holds walk's refusal. P-154 (`POSITIONS.md:67`) says "The tuples' own rule is not decided here."
- **Rest of the paragraph:** rows 511 and 774.
- **Verdict:** **move** to `library.md` as a new bullet. The weakest fit of the moves to `library.md`.

### 10. L74: the checker types a call written as an argument again

- **Passage** (L74, 274 characters):
  > **Only the checker gives a call written as an argument the enclosing call's context (P-51).** If the enclosing call fails as written, the checker types the inner call again against each declaration's parameter type. So `takesBox64(mk())` compiles for `mk[\T\](): BoxT[\T\]`.
- **Goes to:** `compiler.md`, "The checker's gaps" (heading at `:170`), a new bullet before `:180` (the reduction without its static argument, also an inference bullet).
- **Around it:**
  - `compiler.md:179`:
    > a static argument written at a top-level call, against its parameter's bound (ledger row 470).
  - `compiler.md:180`:
    > A reduction without its static argument, whose bound names its parameter, such as `SUM`: the checker reports a type error in its body as the big operator's refusal, 'is not applicable to an argument of type ()' (ledger row 1015). Write the static argument to read the body's error.
- **Already there:** no. P-51 and F-221 hold it in the record.
- **Fit:** Weak. The reader is a checker fixer who works on inference. The heading names gaps, but most bullets open with the rule they fall short of (`:172`, `:176`, `:183`, `:184`). The default it corrects is weak: Java and Scala also type an argument against its parameter (the review); this departs from them only at an overloaded call. A program writer acts only on walk's half, row 705, a defect.
- **Conflicts:** none.
- **Checked:** `compiler_tests/InferCallArgumentContext.fss:16`: `b11(): String = takesBox64(mk())`, run by `InferCallArgumentForms.test`. P-51 (`POSITIONS.md:50`), F-221.
- **Rest of the paragraph:** row 705 and its workaround; `interpreter.md` does not hold them.
- **Verdict:** **move** to `compiler.md` as a new bullet.

### 11. L76 to L79: the three `where` forms

- **Passage, the forms and conditional extension** (L76, 357 characters):
  > **Three `where` forms are built (P-151).** Conditional extension is an `extends` entry with a `where` clause that binds no variable and states only constraints `T extends SomeTrait`. The type extends the parent only where they hold, as `List[\E\]` extends `LexicographicOrder[\List[\E\],E\] where { E extends StandardTotalOrder[\E\] }`. The other two forms:
- **Passage, the other two forms** (L78 to L79, 226 characters):
  > a condition of a function or method on its own static parameters, or of a method on its trait's, checked at a call;
  > a type variable of a `where` clause in a `comprises` clause, as `AnyList comprises List[\E\] where [\E\]`.
- **Goes to:** `compiler.md`, "The checker's gaps" (heading at `:170`). L76's first sentence leads `:176`. Its definition of conditional extension merges into `:183`.
- **Around it:**
  - `compiler.md:176`:
    > A `where` clause's constraint: the checker checks a function's or functional method's constraint on its own static parameters at the call. At a dotted call, a candidate is not applicable where the receiver's static argument breaks the method's constraint. A trait's or object's own constraint is checked where its type is used, also at a constructor call; only the checker reads it, and the compiled code does not check it.
  - `compiler.md:183`:
    > Conditional extension: the condition holds while the checker checks the `extends` entry itself, an object's value parameters and every member. It does not hold for the other `extends` entries, the static parameters, the declaration's own `where` clause, and the `excludes` and `comprises` clauses.
  - `compiler.md:184`:
    > A `comprises` clause that lists a type at a `where`-clause variable, as `NatParam comprises { N[\n\] } where [\ nat n \]` or `AnyList comprises List[\E\] where [\E\]`: at a call, the checker gives the variable a fresh size or type, equal only to itself.
- **Already there:** L78 and L79, wholly, for the checker. `:176` is L78, a method's condition on its trait's parameters included. `:184` names L79's form with the same example. `:183` uses "Conditional extension" without defining it; L76 defines it.
- **Fit:** Good for a checker fixer: the three bullets are the checker's reading of the three forms. Partial for a library editor, who writes `where` clauses (`library.md:26` shows one) and does not load `compiler.md`. The mistake the passage prevents, a fourth form read as unconditional (L81; no row), is a program writer's.
- **Conflicts:** A tension. `compiler.md:176` says that "A trait's or object's own constraint is checked where its type is used". That is a fourth form that the checker reads, beside L76's "Three `where` forms are built". P-151 (`POSITIONS.md:65`) names only the three. The merged text has to say where the fourth stands.
- **Checked:** P-151; `Library/List.fsi:69`-`70` for L76's example; `compiler.md:176`, `:183` and `:184` as quoted.
- **Rest of the paragraph:** L81: the fourth form read as unconditional (no row), rows 774, 777 and 867, and the code generator's silence on a declaration's own clause (no row; also `compiler.md:84`).
- **Verdict:** **L78 and L79: already there, delete. L76: move**, merged into `compiler.md:176` and `:183`.

### 12. L83: sizes compared by their written form

- **Passage** (L83, 495 characters):
  > **Sizes are compared by their written form (P-55).** The checker checks sizes against their kind, and the runtime carries each as a descriptor. Two sizes are equal when they are written alike after numeral arithmetic: `2 3` is `6`, but `s0 s1` is not `s1 s0`. A static parameter is not known to differ from a numeral, so in `typecase N[\b0\] of N[\0\] => ...` the arm is reachable. The checker refuses a size power above the exponent 4096, except of 0, 1 or -1. Walk refuses a negative exponent.
- **Goes to:** `compiler.md`, "The checker's gaps" (heading at `:170`), a new "Sizes" bullet after `:184`, which already speaks of fresh sizes.
- **Around it:**
  - `compiler.md:184`:
    > A `comprises` clause that lists a type at a `where`-clause variable, as `NatParam comprises { N[\n\] } where [\ nat n \]` or `AnyList comprises List[\E\] where [\E\]`: at a call, the checker gives the variable a fresh size or type, equal only to itself. Where the variable is a size, a compiled call that passes a value of such a trait where a listed type is expected fails the JVM's verification (ledger row 307).
- **Already there:** In part. `SKILL.md:90`: "A static argument is a type, or a size as a descriptor from `RTTIsize.of`." That is the runtime half of the first sentence. The rest is in no part.
- **Fit:** Good for the compiled path: the checker's and the class loader's sizes. A worker who compiles the APL model program, written over sizes, loads `compiler.md`. Walk's one sentence ("Walk refuses a negative exponent.", 33 characters) would sit in a compiled part.
- **Conflicts:** none.
- **Checked:** The checker refuses a size outside its kind's values: "Ill-formed static argument", "out of range for a nat parameter" (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/TypeWellFormedChecker.scala:156`-`185`). A power of a base other than 0, 1 or -1 above the exponent 4096 is left uncomputed, and so refused (`runtimeSystem/Naming.java:1220`-`1237`, `sizeOp`). Both are revival code: neither name is at `a874948ac`; `7fd8fddc8` built them for P-55. The limit follows from the kinds: such a power is at least 2^4097, outside `NN32` and `ZZ32`. So it is not a defect. P-55 (`POSITIONS.md:54`) holds the written form and the reachable `typecase` arm.
- **Rest of the paragraph:** row 675, the class loader's Java exception.
- **Verdict:** **move** to `compiler.md` as a new bullet.

### 13. L99: a numeral type, and a program's own number type

- **Passage, the numeral type** (L99, 156 characters):
  > Write a numeral type only as the parameter type of a coercion or an operator. The checker refuses it as the type of a variable, a field or a return (P-174).
- **Passage, the own number type** (L99, 1,162 characters):
  > A program's own number type takes a numeral through a coercion generic over its numbers, which its body declares, as `value object Byte(b: ZZ32)` declares `coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\]) where { v < 256 }`. With a radix point, write `coerce[\nat n, nat m, nat r, nat v\](x: RadixPointNumeral[\n, m, r, v\])`. The static arguments of either form are naturals of any size. In the body, each converts where it stands, into the type that its place fixes. A numeral whose number does not fit there is refused: by the checker statically, by walk when the place where the program writes the numeral runs. It is a `ZZ` only where nothing fixes a type (P-174, P-173, P-40). So `Byte`'s body is `Byte(v)`. The `where` clause bounds the numerals that the type takes. The checker refuses statically a numeral that breaks it, as `300` here: 'The numeral 300 does not meet the where clause of the coercion to Byte.' Walk refuses it when the binding runs. A negative constant, as `-3`, reaches the type as the type's prefix `-` on the coercion's result for `3`, so a type without `-` refuses it.
  > Without such a coercion, the type refuses a numeral.
- **Goes to:** the own number type to `library.md`, "The curator's decisions on the library" (heading at `:20`), a new bullet after `:23`.
- **Around it:**
  - `library.md:22`:
    > Scalar ranges are over `ZZ32` only.
  - `library.md:23`:
    > `ZZ32` and numerals convert into `RR64` implicitly. `ZZ64` converts into `RR64` only explicitly, by `asFloat`.
  - `library.md:24`:
    > For arithmetic that wraps on overflow, use the wrapping operators ∔ `DOTPLUS`, ∸ `DOTMINUS` and ⨰ `DOTTIMES`.
- **Already there:** The first two sentences, in substance: `interpreter.md:29` ("The rules refuse it, as the compiled checker does. Walk refuses it at load as a return type, a variable's, a field's or an object's value parameter's type, ...") and `compiler.md:145` (the checker's message). But `:29` is the bullet of row 1135, so the rule leaves with it when that row is fixed. `compiler.md:93` holds the compiled half of the paragraph's sentence on when the coercion runs.
- **Fit:** Moderate. `SKILL.md:134` sends the number types' details to `library.md`. The library's eight types declare these same coercions (`Library/FortressLibrary.fsi:298`-`299`, `:405`-`406`), so a program's own type copies the library's form, and a library editor who adds a coercion is a reader. But the workers who most often declare an own number type are those of the number rungs, in tests (`tests/NumeralCoercionBodyWalk.fss`, `NumeralMostSpecificWalk.fss`, `NumeralStaticDesignWalk.fss` each declare `Byte`). They load `library.md` only for a library edit.
- **Conflicts:** none with this text. `library.md:23` beside it is false today (item 14).
- **Checked:** the `Byte` coercion of the three walk tests; the checker's message, `scala_src/typechecker/CoercionOracle.scala:232` and `compiler_tests/XXXNumeralWhereRefusedCompiled.test`; P-174 and P-176 (`POSITIONS.md:107`, `:108`).
- **Rest of the paragraph:** when each path computes the coercion and "Each run of that place reuses it (P-176)" (the compiled half is `compiler.md:93`); the `array1` and `array2` sentence, row 729, uncited; the pointer.
- **Verdict:** **the numeral type: already there, delete. The own number type: move** to `library.md` as a new bullet.

### 14. L103: conversion at a call, and promotion

- **Passage, walk and the checker** (L103, 252 characters):
  > **Arguments convert by declared coercions, and a generic call promotes.** Walk converts a value other than a numeral at a call, a typed binding and an assignment, and chooses the coercion by the run-time value; the checker chooses it statically (P-59).
- **Passage, promotion and ambiguity** (L103, 422 characters):
  > Promotion instantiates a generic declaration at the narrowest type into which all its arguments coerce (P-74). So `f[\T\](a: T, b: T)` on a `ZZ32` and a `ZZ64` runs at `ZZ64`.
  > Where several declarations apply only by coercion and none is more specific, both paths stop: "Ambiguous coercion". If one of them takes the call's numerals at their default, it runs instead: `1.0 s` for `s: ZZ32` is `RR64`'s product, not `QQ`'s.
- **Goes to:** promotion and ambiguity to `library.md`, "The curator's decisions on the library" (heading at `:20`), `:23`, after its two sentences.
- **Around it:**
  - `library.md:22`:
    > Scalar ranges are over `ZZ32` only.
  - `library.md:23`:
    > `ZZ32` and numerals convert into `RR64` implicitly. `ZZ64` converts into `RR64` only explicitly, by `asFloat`.
  - `library.md:24`:
    > For arithmetic that wraps on overflow, use the wrapping operators ∔ `DOTPLUS`, ∸ `DOTMINUS` and ⨰ `DOTTIMES`.
- **Already there:** The first sentence: `interpreter.md:22` ("Walk chooses a coercion by the value at run time. The specification and the compiled path choose it statically.") and `:47` ("It converts by coercion at dispatch"). P-59 makes it walk's accepted limit, with two `XXX` tests, which `:22` names.
- **Fit:** Good subject: `:23` is the library's conversions between number types, and promotion is the next step of the same rule (P-74). `SKILL.md:134` sends it there. Reader: a library editor who writes generic numeric code. A test that calls a generic at mixed widths is written by any worker.
- **Conflicts:** Yes, in the receiving sentence. `library.md:23` says "`ZZ64` converts into `RR64` only explicitly, by `asFloat`." No library file declares `asFloat` since `dad1b1c96` (grep of `Library/*.fsi`, `*.fss` and `ProjectFortress/LibraryBuiltin/`: no hit). Each number type declares `getter asRR64()` (`Library/FortressLibrary.fsi:323`, `:414`, `:528`). The review found this word false in the orientation (L93, L112, L116), not here. Correct `:23` in the same edit.
- **Checked:** `compiler_tests/XXXInferAmbiguousCoercion.test` ("Ambiguous coercion"); P-74 (`POSITIONS.md:91`); P-46 (`:45`) for the numeral at its default.
- **Rest of the paragraph:** rows 387 (`interpreter.md:30`), 1083, 395 and 511.
- **Verdict:** **the first sentence: already there, delete. Promotion and ambiguity: move**, merged into `library.md:23`, with its `asFloat` corrected.

### 15. L105: a numeral can run a more specific declaration

- **Passage** (L105, 443 characters):
  > **A numeral can run a more specific declaration than the one that fits its default type (P-46).** On both paths, a call with a numeral runs the declaration that fits the numeral's default type, unless the numeral's coercion reaches another declaration whose declared parameter types are strict subtypes of the first one's. Then the other runs. So `k(5)` runs `k(x: NN32)` beside `k(x: Any)`, but `f(1.5)` runs `f(x: RR64)` beside `f(x: RR32)`.
- **Goes to:** nowhere; it stays. Second choice: `tests-writing.md`, "A test program" (heading at `:15`), after `:35`.
- **Around that place:**
  - `tests-writing.md:35`:
    > A test of run-time arithmetic or concatenation needs a variable operand, not a literal, because an expression of literals alone folds before the run (`revival-changes.md`, "Numbers").
  - `SKILL.md:134`:
    > A conversion does not change which declaration runs when one already fits. A numeral is the one exception: it can run a more specific declaration that its coercion reaches.
- **Already there:** In part. `SKILL.md:134` gives its one-line form (quoted above). `interpreter.md:27` holds walk's departure (row 1016).
- **Fit:** Almost every test passes numerals to overloads over number types, on both paths, and asserts which declaration ran. The one-line form does not say when the numeral's declaration wins: strict subtypes, else the declaration that the default fits. Nor does it give the counter-example, `f(1.5)` beside `f(x: RR32)`. Those decide what a test should assert (regression quiz, question 34). `tests-writing.md` reaches the same workers, but the rule governs the library and the model too.
- **Conflicts:** none.
- **Checked:** `tests/NumeralMostSpecificWalk.fss`, `compiler_tests/NumeralMostSpecificCompiled.fss`; P-46 (`POSITIONS.md:45`).
- **Rest of the paragraph:** rows 1016 (`interpreter.md:27`) and 1017.
- **Verdict:** **stays.** Every worker who writes a test needs it, on both paths.

### 16. L122: the reduction's unwritten static argument

- **Passage, to move** (L122, 437 characters):
  > **Where a reduction's bound names its parameter, as for `SUM`, `PROD`, `BIG MAX` and `BIG MIN`, the two paths fix an unwritten static argument from different places.** The argument is written as in `SUM[\ZZ32\][j <- 0#n] f(j)`.
  > So `x: RR64 = SUM[j <- 0#n] f(j)` sums `ZZ32` elements in `RR64`, not in the body's type. A reduction whose bound does not name its parameter takes its bound, or the expected type where the bound does not fit.
- **Passage, already in `library.md`** (L122, 159 characters):
  > Without it, the checker takes the reduction's expected type, and the body's type only where there is no expected type or it does not fit the reduction's bound.
- **Goes to:** `library.md`, "The curator's decisions on the library" (heading at `:20`), `:25`, merged into its sentence on a call without the static argument.
- **Around it:**
  - `library.md:25`:
    > The element type is written before the generators, as in `SUM[\ZZ32\][j <- 0#n] f(j)`. For a call without it, the checker takes the reduction's expected type, or else its body's type (`revival-changes.md`, "Reductions and comprehensions"). Walk runs such a call at its value's declared type, or else at the join of its elements' run-time types.
- **Already there:** The second sentence, nearly: `:25` says the same, without "or it does not fit the reduction's bound". Walk's half, the paragraph's next sentences, is `:25`'s next sentence and `SKILL.md`'s "Static parameters" bullet.
- **Fit:** Good. `SKILL.md:135` sends reductions to `library.md`, and `:25` already points back here for this rule. Readers: a library editor (regression quiz, question 9a), and a program writer who sums into a declared type (9b), whom `SKILL.md:135` sends there.
- **Conflicts:** none; `:25` is a shorter form of the same rule.
- **Checked:** F-59 ("the compiled checker takes an unwritten one from the reduction's expected type, else from the type of its body"); F-221; `compiler_tests/InferBigOperatorExpectedType.test`.
- **Rest of the paragraph:** walk's instance (also `SKILL.md` and `:25`) and its message.
- **Verdict:** **the second sentence: already there, delete. The rest: move**, merged into `library.md:25`.

### 17. L124: a call's argument has no expected type

- **Passage** (L124, 154 characters):
  > A call's argument has no expected type where the call is accepted without one. So as a call's argument, a reduction sums in its body's type on both paths.
- **Goes to:** `library.md:25`, with item 16.
- **Around it:**
  - `library.md:25`:
    > For a call without it, the checker takes the reduction's expected type, or else its body's type (`revival-changes.md`, "Reductions and comprehensions"). Walk runs such a call at its value's declared type, or else at the join of its elements' run-time types.
- **Already there:** no.
- **Fit:** As item 16.
- **Conflicts:** none.
- **Checked:** F-221: the checker retries an argument only where the enclosing call is not accepted otherwise, and a big operator is an argument of `__bigOperator` once desugared.
- **Rest of the paragraph:** rows 1008 and 1007, and walk's departures 716 and 436 (both already `library.md:25`) and 717.
- **Verdict:** **move**, with item 16.

### 18. L136: a function without a return type takes the api's

- **Passage** (L136, 156 characters):
  > A component's function that leaves out its return type takes the api's declaration at its parameter types. With none or several, the checker types the body.
- **Goes to:** `library.md`, "Designing a change" (heading at `:29`), `:38`, after its third sentence.
- **Around it:**
  - `library.md:38`:
    > In an api, declare each top-level function and each member of a trait or object at the header that the component gives it. A function's header is its name, its static parameters with their bounds, its modifiers, its `throws` clause, its parameters' modifiers and types, and its return type. A function's parameters' names and a `where` clause do not count, but each static parameter's name counts (ledger row 836). Give an object's value parameters the api's names, because they are its fields (`compiler.md`, "Traps of the compiled path").
- **Already there:** no. F-254 holds it in the record.
- **Fit:** Good. The bullet is how an api's header and a component's header match, for the export check. The library's components are where a function leaves out its return type (F-254 names `BIG LEXICO`, `Library/FortressLibrary.fss:131`). A compiled program with its own api meets it too; `compiler.md:166` and `:168` hold that path's api traps.
- **Conflicts:** none. `:38` asks the api to declare the component's header; a component that leaves out its return type takes the api's. It is the same match from the other side.
- **Checked:** `compiler_tests/OmittedReturnTypeFromApi.test` (link, run, PASS); F-254 (`scala_src/typechecker/ApiTypeExtractor.scala:77`-`126`): "With none or several, it takes none".
- **Rest of the paragraph:** "Write every parameter type" and row 405. The curator's answer of 2026-11-30 (`HELD.md`, 21:3x) keeps that rule until inference is built.
- **Verdict:** **move** to `library.md:38`.

## Totals

Measured, in characters, by the passages as quoted above:

- **Already there, so deleted: 1,534.**
  - L13, P-157: 332
  - L34: 302
  - L50, the numeral: 107
  - L78 and L79: 226
  - L99, the numeral type: 156
  - L103, the first sentence: 252
  - L122, the second sentence: 159
- **Move: 7,001.**
  - L13, the rule: 761 (`interpreter.md`)
  - L19 to L22: 504 (`interpreter.md`)
  - L30: 449 (`interpreter.md`)
  - L36 to L41: 633 (`library.md`)
  - L43: 226 (`compiler.md`)
  - L50: 448 (`library.md`)
  - L55: 523 (`library.md`)
  - L74: 274 (`compiler.md`)
  - L76: 357 (`compiler.md`)
  - L83: 495 (`compiler.md`)
  - L99, the own type: 1,162 (`library.md`)
  - L103, promotion: 422 (`library.md`)
  - L122: 437 (`library.md`)
  - L124: 154 (`library.md`)
  - L136: 156 (`library.md`)
- **Stay: 1,029.**
  - L11: 586
  - L105: 443
- **Leave the skill: 0.** None.
- **All: 9,564.**

The growth of each receiving part, before merging:

- `library.md`: +3,935, from 10,269 to 14,204 characters.
- `interpreter.md`: +1,714, from 25,450 to 27,164 characters.
- `compiler.md`: +1,352, from 46,078 to 47,430 characters.
- `specification.md`, `tests-writing.md` and the other parts: none.

Judged: merging saves some of it. In `interpreter.md`, items 3 and 4 add about half of their characters, because `:61` and `:84` say the rest for walk; I estimate +1.3K net, with item 5's few words. In `compiler.md`, items 7 and 11 merge into bullets that hold their other halves: about +1.2K net. In `library.md`, little merges: about +3.9K net.

The orientation, 34,495 characters today, would keep 25,960 after this placement. The review's kinds b and c (8,333) and d (2,457) are outside this placement.

## The trap sections

The curator recalled that area parts already hold sections on each path's traps. They do:

- `compiler.md`, "Traps of the compiled path" (`:131` to `:168`) and "What the compiled path cannot compile yet" (`:36` to `:88`).
- `interpreter.md`, walk's departures from "Numbers" (`:24` to `:35`) and the departures in "What walk checks" (`:67` to `:81`).

Each item there is a defect with its row and a workaround. None of the passages above is one. So they fit the orientation's departures, the review's kind (b), not these rules. Of the 42 rows that the orientation cites, 12 are already in an area part:

- `interpreter.md`: 387, 416, 806, 962, 1016.
- `compiler.md`: 307, 867, 962, 1037, 1094, 1106.
- `library.md`: 436, 716.
- Row 551 is in `interpreter.md:86` in substance, without its number.

## Decisions

- **The passages are the review's list, its kind (a) sentences only.** It lists them by line, so I derived nothing. The alternative, whole paragraphs, would move defects (kind b) that P-180 sends to the ledger. Each item names what its paragraph leaves behind.
- **A rule that two parts' readers need goes to the part that reaches more of them, with a pointer from the other.** The alternative, a copy in each, is what the curator asks to avoid. No decision of the curator covers this; I acted on `SKILL.md:204`'s list of who loads what.
- **"Stays" only where every worker who writes Fortress meets the rule.** Two passages pass: L11 and L105. Several others are shared by two areas (items 2, 3, 4, 6); I placed them, and said in "Fit" who reads across.
- **"Already there" counts a sentence whose substance a part states, not only its words.** Only L13's P-157 sentences are word for word. Each item quotes both, so the curator can judge.
- **The growth is the characters moved.** The net after merging is my estimate, not measured.
- **The two walk probes were run, not committed.** No gated test held those two walk claims; the brief made this an analysis. Their programs are in item 3, with their output.

## Questions for the curator

1. **Where do the checker's own rules go in `compiler.md`?** Four passages (items 7, 10, 11, 12) are rules of the checker, and the part has no section for them.
   - Way (i): bullets in "The checker's gaps", whose bullets mostly open with a rule already.
   - Way (ii): the same, with the section renamed to say that it holds the checker's rules and their gaps.
   - Way (iii): a new section beside it.
   - Way (i) keeps the headings as they are.
2. **Should `library.md` take about 3,935 characters of rules for writing Fortress?** Items 6, 8, 9, 13, 14, 16, 17 and 18 would grow it by about 38 %. `SKILL.md:134` and `:135` already send the number types, the algebra and the reductions there.
   - Way (i): yes, as placed.
   - Way (ii): only the items whose fit is good (6, 8, 16, 17, 18); 9 and 13 stay in the orientation.
   - Way (iii): none; the budget is raised.
   - Way (iii) keeps today's files.

## Report items

- **Defects.** None newly measured in the tree. In the skill: `library.md:23` says that `ZZ64` converts into `RR64` "by `asFloat`", false since `dad1b1c96` (item 14). The review did not list it, since it read only the orientation. The tension between `compiler.md:176` and L76 (item 11). Row 537 (item 1) is open and in no part of the skill.
- **Sentences of the specification made false.** None: no change to the tree.
- **Points to report.** The brief's six points, for each passage, in items 1 to 18; the totals and the growth in "Totals".
- **For FACTS.** None.
- **Commands.**
  - The passages and their counts: Python, the review's sentence split `` re.split(r'(?<=[.!?:])\s+(?=[A-Z`\'"*(]|\*\*)', line) `` on each line of `revival-changes.md`, and `len` of each passage cut at its first and last words.
  - The walk probes: the setup lines of `build-and-caches.md`, then `bin/fortress P.fss` in a scratch folder.
