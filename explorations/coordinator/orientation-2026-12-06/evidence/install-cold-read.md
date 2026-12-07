<!-- The cold read of the install of the orientation consolidation into fortress-repo: commit c4bc8a518 on base 72cec3d0a, in the worktree /home/user/fortress-skills-1204b (branch skills-2026-12-04b). Read by the standing brief, explorations/coordinator/skill-cold-read-brief.md, 2026-12-07. Parts judged: SKILL.md, references/revival-changes.md (whole), and the passages moved into references/compiler.md, interpreter.md and library.md. sources.md not judged. Line numbers are those of c4bc8a518. -->

# Cold read: the install of the consolidated revival part

## 1. The lint

Run from `/home/user/fortress`, and again from the worktree with its own copy (the two copies are the same file):

    python3 explorations/coordinator/tools/skills-lint.py <worktree>/.claude/skills/fortress-repo/SKILL.md \
      <worktree>/.claude/skills/fortress-repo/references/revival-changes.md \
      <worktree>/.claude/skills/fortress-repo/references/compiler.md \
      <worktree>/.claude/skills/fortress-repo/references/interpreter.md \
      <worktree>/.claude/skills/fortress-repo/references/library.md

Output: none. Exit 0. No hits.

## 2. What I would do differently, section by section

The method: I read `SKILL.md` and `revival-changes.md` whole, as the core asks, then each area part as a worker of that area. A walk worker reads `interpreter.md`, not `compiler.md` or `library.md` (`SKILL.md:204`). A library worker reads `interpreter.md` and `library.md`, not `compiler.md`. A compiled-path worker reads `compiler.md`.

### SKILL.md

- "The phases", step 5: walk does not type-check now, and will after the switch-over. I would do nothing differently.
- "Fortress as a language", static parameters: some cases get `Bottom` under walk. I cannot tell which cases without the ledger.
- Numbers: the record's word "tower" means the flat number types. I would read the record right.
- Loops and reductions: a clause form is a reduction with bracketed generators. No action follows. The term is used nowhere in the skill.
- "The parts": I would expect dispatch, traits, `where` clauses, numbers and reductions in `revival-changes.md`, and all of a rule there.

### revival-changes.md

- Opening: a P-N sentence is a decision. The papers win over the Working Draft. A path that departs from a rule has a defect: record it by `tests-writing.md`. Where no rule here decides, explore. The rules are the one library's. The prelude's gaps are in `compiler.md`; do not fix them. Limit I cannot see: several rules are no longer "here" (flag R3).
- Dispatch and overloading: overloads may differ only in static parameters. The most specific declaration runs. Duplicates are found wherever `self` stands. Give a trait with its own `+`, `-`, `MIN` or `MAX` one of three fixes. The checker misses the clash across components.
- Traits and objects: walk runs a type that breaks the exclusion rule. `override` widens. In a self-typed trait, `self` is an intersection. Bound an index parameter by `Index`. Default `=` is `SEQV`; give a value object its own `=`.
- Static parameters, `where` clauses and sizes: three `where` forms are built, and three silent defects. I find no rule on sizes, though the heading names them.
- Numbers: I would write `ZZ32` for `Int`, not extend a number type, rely on a numeral converting where it stands, give my own type a numeral coercion, write a variable operand to test run-time arithmetic, use getters and low-bits functions, use `DIV` to truncate, and not call number methods on a `T extends Number`.
- Reductions and comprehensions: the two paths sum in different types at some declared types. I am not told what to write instead. A reduction without identity lifts to `Maybe`.
- Implementation limits: write every parameter type. Walk's implicit strided subscript is wrong.

### compiler.md

- "The compiler's prelude, until the switch-over", the new list: I would not use `QQ`, `Index`, tuple `=`, `big`, the getter `asRR64`, integer `/` or wide powers in a test compiled against the prelude. I cannot tell which operators are the `BOX` and `DOT` ones.
- "The checker's gaps", changed bullets: the checker reads `self` as the intersection only in its exclusion test. The checker fixes an unfixed type parameter by the intersection of its bounds, and retypes an argument call. Sizes compare by written form. `reflect` makes a `NatParam`. Conditional extension is defined. I find P-152 only by going to `interpreter.md`.

### interpreter.md

- "How walk evaluates a program", new paragraphs: walk infers a dotted generic method's static arguments, prints an open parameter as `OPEN`, and compares declared domains, then instances. Walk's messages for a numeral out of range name the place.
- "What walk checks", changed bullets: a `comprises` clause speaks of values (P-60). Exclusion is read over the whole tuple of parameter types (P-152). Bodies cover an inherited abstract method together (P-147). I would expect walk to load every generic `+` beside `AdditiveGroup`'s (flag I2).

### library.md

- "The curator's decisions on the library", changed bullets: the `Byte` numeral coercion and its radix form; the extra `SUM` rules; the `Index` tuple rules; the order of pairs, triples and lists.
- "Designing a change", the api bullet: a component function without a return type takes the api's.

The second question (repair history, or detail that changes no action): `SKILL.md:72` (a plan, flag S1) and the clause-form definition (`revival-changes.md:104`, flag R15). No repair history in the changed text.

## 3. The flags

### SKILL.md

**S1.** `SKILL.md:72`.
- Passage: "Walk will run it after the switch-over (P-12)."
- Kind: detail that changes no action (second question).
- Problem: a worker does nothing differently for a plan of a later stage.
- Confidence: low.
- Fix: delete.

**S2.** `SKILL.md:133`.
- Passage: "Some other cases still get the empty type `Bottom` under walk (ledger R-591, R-612, R-587)."
- Kind: gotcha left out; a claim a worker could not check.
- Problem: the three cases that the old pointer led to are gone from the skill, so a worker who meets `Bottom` must query three ledger rows to know if its case is one.
- Confidence: medium.
- Fix: restate: "Walk gives `Bottom` to a type parameter with two bounds, neither below the other (ledger R-591), to one that an argument bounds only from above by a bound that names another static parameter (R-612), and to one that only the result of a function expression without a return type fixes (R-587)."

### references/revival-changes.md

**R1.** `revival-changes.md:5`.
- Passage: "Do not copy its examples that the revised text marks "Not allowed""
- Kind: term not defined.
- Problem: "the revised text" is not named; the worker must guess that it is `Specification/`.
- Confidence: low.
- Fix: restate: "Do not copy its examples that the revised specification, `Specification/`, marks "Not allowed": they break the exclusion rule (P-97)."

**R2.** `revival-changes.md:7`.
- Passage: "Where walk and the compiled path differ, or either departs from a rule here, the path has a defect, not a rule (P-180)."
- Kind: reads two ways.
- Problem: where the two paths differ, "the path" does not say which one has the defect, and "not a rule" reads as part of the defect.
- Confidence: low.
- Fix: restate: "A path that departs from a rule here has a defect. Where walk and the compiled path differ, the difference is a defect, not a rule (P-180)."

**R3.** `revival-changes.md:7`, with the sections at lines 13, 30 and 54.
- Passage: "If no rule here decides the case, explore it."
- Kind: gotcha left out (rules moved out of "here").
- Problem: these rules now live only in an area part that another area's worker does not load. Such a worker finds no rule here and explores a case that a P-N entry decides. `exploring.md:41-42` also sends it to this part alone.
  - P-152, exclusion over the whole tuple: `interpreter.md:69`. A compiled-path worker gets a pointer; nothing points a library worker's reader of this part to it.
  - P-60, what a `comprises` clause covers: `interpreter.md:63`. No pointer from `compiler.md`.
  - P-147, bodies that cover an inherited abstract method: `interpreter.md:92`. No pointer from `compiler.md`.
  - P-48 and P-51, how a call fixes a type parameter: `compiler.md:182`. A walk or library worker never loads it.
  - P-55, sizes: `compiler.md:188` (flag R9).
  - P-154, the order of pairs, triples and lists: `library.md:29`. A walk or compiled-path worker never loads it. The checker's `List` rule is a checker rule.
  - The return type that a component function takes from its api: `library.md:40`. A checker rule; a compiled-test writer never loads it.
- Confidence: high.
- Fix: put each both-path rule back here in one bold sentence with its P-N, and point to the area part for the detail. At least add a pointer line to each section, as: "`interpreter.md`, "What walk checks", gives three more rules for both paths: exclusion over the whole tuple of parameter types (P-152), what a `comprises` clause covers (P-60), and how bodies cover an inherited abstract method (P-147)." In "Static parameters ...": "`compiler.md`, "The checker's gaps", gives how a call fixes a type parameter (P-48, P-51) and how sizes compare (P-55)." In "Traits and objects": "`library.md` gives the order of pairs, triples and lists (P-154)."

**R4.** `revival-changes.md:7` and `:9`.
- Passage: "Record or fix it as `tests-writing.md`, "How a defect is recorded", says." and "It holds a defect, or a case that no rule decides yet."
- Kind: gotcha left out.
- Problem: the old part said which test each kind of row gets (an `XXX` test where a rule decides, a plain test where none does). `tests-writing.md` asks whether "the specification settles it", so a worker must work out that a rule here counts.
- Confidence: low.
- Fix: restate at line 9: "Where a rule here decides a row's case, assert the rule's answer in an `XXX` test. Where none decides it, assert today's behaviour in a plain test and cite the row."

**R5.** `revival-changes.md:11`.
- Passage: "which lacks much of "Numbers": `QQ`, `Index`, `/` except at `RR64`, and some conversions and powers."
- Kind: reads two ways.
- Problem: `Index` and `SEQV` are in "Traits and objects", so a worker who looks for the `Index` rule under "Numbers" does not find it.
- Confidence: low.
- Fix: restate: "which lacks rules of "Numbers" and "Traits and objects": `QQ`, `Index`, `=` over `Any`, `/` except at `RR64`, and some conversions and powers."

**R6.** `revival-changes.md:15`.
- Passage: "The more specific declaration's return type must fit at every instance that the argument types allow."
- Kind: reads two ways.
- Problem: "fit" names no type to fit.
- Confidence: low.
- Fix: restate: "The more specific declaration's return type must be a subtype of the other's at every instance that the argument types allow."

**R7.** `revival-changes.md:17`.
- Passage: "Two functional methods with equivalent parameter types are duplicates, wherever `self` stands."
- Kind: gotcha left out.
- Problem: without the dropped example, a Java or Scala reader does not see that `self` in two positions makes one parameter list.
- Confidence: low.
- Fix: add: "So `f(self, y: S)` beside `f(x: S, self)` in a trait `S` is refused."

**R8.** `revival-changes.md:22`.
- Passage: "The Meet Rule asks for a declaration that covers the meet of two overloads"
- Kind: term not defined.
- Problem: "meet" is lattice language that a Java worker may not hold; the part uses "intersection" elsewhere.
- Confidence: low.
- Fix: restate: "The Meet Rule asks for a declaration that covers the meet, the intersection of the domains, of two overloads that neither exclude each other nor nest."

**R9.** `revival-changes.md:54`.
- Passage: "## Static parameters, `where` clauses and sizes"
- Kind: gotcha left out.
- Problem: the section holds no rule on sizes. P-55 moved to `compiler.md:188`, which a walk or library worker does not load, so it explores a size comparison that P-55 decides.
- Confidence: high.
- Fix: restore one rule here: "**Sizes are compared by their written form (P-55).** `2 3` equals `6`, but `s0 s1` does not equal `s1 s0`. `compiler.md`, "The checker's gaps", "Sizes", gives the rest."

**R10.** `revival-changes.md:59`.
- Passage: "a function's or method's condition on its own static parameters, checked at the call;"
- Kind: gotcha left out.
- Problem: the old form also held a method's condition on its trait's static parameters. Without it, a worker reads such a condition, as `atMost`'s `where { I extends Index }` (`library.md:27`), as not built.
- Confidence: medium.
- Fix: restate: "a function's or method's condition on its own static parameters, or a method's condition on its trait's, checked at the call;"

**R11.** `revival-changes.md:60`.
- Passage: "a `where`-clause variable in a `comprises` clause."
- Kind: term not defined.
- Problem: the example was dropped, and a worker new to Fortress cannot picture the form.
- Confidence: medium.
- Fix: restate: "a `where`-clause variable in a `comprises` clause, as `E` in `AnyList comprises List[\E\] where [\E\]`."

**R12.** `revival-changes.md:72`.
- Passage: "**Not settled (R-1064):**"
- Kind: a decision's status; term not defined (line 9 defines only "Silent defect").
- Problem: the label states a status and gives no action. The worker cannot tell what to do differently from a "Silent defect" line.
- Confidence: medium.
- Fix: delete the label. Keep the sentence with its row, and end it with the action: "Check that each name in a tuple arm names a type."

**R13.** `revival-changes.md:80`.
- Passage: "`library.md` gives the form, with `Byte`."
- Kind: gotcha left out (makes the worker search).
- Problem: the radix-point form, the `where` bound and the body `Byte(v)` are now only in `library.md`, which a walk or compiled-path worker who tests a numeral coercion does not load.
- Confidence: low.
- Fix: add: "With a radix point, write `coerce[\nat n, nat m, nat r, nat v\](x: RadixPointNumeral[\n, m, r, v\])`."

**R14.** `revival-changes.md:104`.
- Passage: "**Silent defect (R-1008): at some declared types the two paths sum in different types.** ... So `meth(): RR64 = SUM[j <- 0#4] huge(j)` raises `IntegerOverflow` under walk only."
- Kind: gotcha left out.
- Problem: the old part said what to write; this one does not. A worker who writes a program for both paths knows that the paths differ but must find the remedy. `library.md:26` gives it for the library only.
- Confidence: high.
- Fix: add: "In a program for both paths, write the static argument at such a place, as `SUM[\RR64\][j <- 0#4] huge(j)`."

**R15.** `revival-changes.md:104`.
- Passage: "A clause form is a reduction or comprehension with generators in brackets, as `SUM[j <- 0#n] f(j)`."
- Kind: detail that changes no action (second question).
- Problem: `SKILL.md:135` already defines the term, and no sentence of either file uses it after.
- Confidence: low.
- Fix: delete here. Keep the one in `SKILL.md` only if the record's output uses the term.

**R16.** `revival-changes.md:104` and `library.md:26`.
- Passage: "the checker takes the expected type of the place (`library.md`)" and "For a call without it, the checker takes the reduction's expected type, or else its body's type (`revival-changes.md`, "Reductions and comprehensions")".
- Kind: makes the worker search (circular pointer).
- Problem: each part sends the reader to the other for the same rule.
- Confidence: low.
- Fix: delete the pointer in `library.md:26`. Keep the one here, which leads to the fuller text.

**R17.** `revival-changes.md:110`.
- Passage: "Inference is not built (R-405)."
- Kind: reads two ways.
- Problem: read alone, it says that no inference is built, against P-48 and walk's inference of static arguments.
- Confidence: medium.
- Fix: restate: "Inference of a parameter's type is not built (R-405)."

**R18.** `revival-changes.md`, "Numbers" (`:80`, `:86`) and "Implementation limits" (`:108`).
- Passage: none. These silent departures of the old part were dropped:
  - walk takes a `Maybe` as an `if` condition, which the checker refuses;
  - walk takes the join, not the promotion, of the elements of a tuple or varargs (R-395, R-511, R-1211, R-1249);
  - `array1` and `array2` give a plain array at a program's own number type.
- Kind: gotcha left out.
- Problem: each gives no error, so the ledger search of `SKILL.md`, "Rules for every task", never starts. A worker copies a team test with a `Maybe` condition, or relies on promotion inside a tuple, and sees no failure under walk.
- Confidence: medium.
- Fix: restore one line each, under "Silent defect" where a row holds it:
  - "Walk takes a `Maybe` as an `if` condition. Write a `Boolean` condition."
  - "**Silent defect (R-395, R-511, R-1211, R-1249):** walk takes the join of a tuple's or varargs' elements, not their promotion."
  - "At a program's own number type, `array1` and `array2` give a plain array, not a `Vector` or a `Matrix`."

**R19.** `revival-changes.md`, several sections.
- Passage: none. These departures that raise an error were dropped, each to its ledger row: R-663, R-675, R-717, R-725, R-805, R-1007, R-1070, R-1083, and the import of `Constants.{infinity}` for an `RR64` infinity.
- Kind: gotcha left out.
- Problem: a worker finds most of these by the ledger search when it meets the error. Two carried a workaround that the worker now has to search for: declare a function at the parameter's arrow type (R-1083), and write both static arguments of `BIG MIN_MAX` (R-1007).
- Confidence: low.
- Fix: restore the two workarounds, one sentence each, in "Numbers" (R-1083) and "Reductions and comprehensions" (R-1007).

### references/compiler.md

**C1.** `compiler.md:36`.
- Passage: "Until the switch-over, the prelude lacks these rules of `revival-changes.md`, "Numbers":"
- Kind: reads two ways.
- Problem: the list holds `Index` and `=` (in "Traits and objects") and the wrapping operators (in `library.md`), so a worker who looks for them under "Numbers" does not find them.
- Confidence: low.
- Fix: restate: "Until the switch-over, the prelude lacks these rules of `revival-changes.md` and `library.md`:"

**C2.** `compiler.md:44`.
- Passage: "Its `RR64` power takes an `RR64` or `ZZ32` exponent (ledger R-441, R-523)."
- Kind: gotcha left out.
- Problem: the moved text cites the rows but drops their behaviours. A compiled `ZZ32` power at a negative exponent gives 0 with no error, and a base of 0 throws a Java exception that no `catch` sees. A worker who writes `2^(-1)` in a prelude test gets 0 silently.
- Confidence: medium.
- Fix: add, from the old part: "At a negative exponent, its `ZZ32` power gives 0 for a base other than 1, -1 and 0, and at the base 0 throws a Java exception that no `catch` sees (ledger R-441, R-523)."

**C3.** `compiler.md:46`.
- Passage: "Its `BOX` operators wrap, its `DOT` operators saturate, and it declares no `DOTTIMES` (ledger R-348)."
- Kind: term not defined.
- Problem: no part names the `BOX` operators. `library.md:25` names only three `DOT` operators, as the one library's wrapping ones. A worker cannot tell which operators to avoid in a prelude test.
- Confidence: high.
- Fix: define the term. Name the operators of each family, as `library.md:25` does, and say that the one library's `DOT` operators wrap.

**C4.** `compiler.md:172`, with `:182`, `:186` and `:188`.
- Passage: "## The checker's gaps" above "- Inference: ...", "- Conditional extension: ..." and "- Sizes: ..."
- Kind: reads two ways.
- Problem: the moved bullets open with a rule and name no gap, so a worker reads a P-48, P-51, P-151 or P-55 rule as a defect to fix, or looks for the rule elsewhere.
- Confidence: medium.
- Fix: move each rule sentence to `revival-changes.md` (flag R3), and leave in this section only the gap that follows it. Otherwise retitle the section "The checker's rules and gaps".

**C5.** `compiler.md:174`, with `interpreter.md:69`.
- Passage: "`interpreter.md`, "What walk checks", gives how both paths read exclusion over the whole tuple of parameter types (P-152)."
- Kind: makes the worker search.
- Problem: a both-path rule sits in walk's part, as a continuation paragraph inside the first bullet of a refusal list. A checker worker must load a second area part and find it there.
- Confidence: medium.
- Fix: move the P-152 paragraph to `revival-changes.md`, "Dispatch and overloading". Point both area parts there.

**C6.** `compiler.md:175`.
- Passage: "(ledger R-1094; `revival-changes.md`, "Traits and objects")"
- Kind: pointer made partly wrong by the change.
- Problem: that section no longer holds R-1094's case; it holds only the definition of a self-typed trait. A worker who follows the pointer for the case finds nothing.
- Confidence: low.
- Fix: restate: "(ledger R-1094; `revival-changes.md`, "Traits and objects", defines a self-typed trait)".

**C7.** `compiler.md:178`.
- Passage: "a function's or functional method's constraint on its own static parameters is one of the `where` forms that P-151 names as built."
- Kind: a record entry named as the source of a rule, with a status ("built").
- Problem: the worker cannot see what P-151 names without opening POSITIONS. `revival-changes.md:56` lists the forms already.
- Confidence: low.
- Fix: restate: "The checker checks a function's or functional method's constraint on its own static parameters at the call (P-151)."

**C8.** `compiler.md:182`.
- Passage: "So `takesBox64(mk())` compiles for `mk[\T\](): BoxT[\T\]`."
- Kind: gotcha left out.
- Problem: the walk side was dropped: walk gives an argument no expected type, so there `mk()` takes its bound (R-705). A worker who writes this form in a test for both paths sees it fail under walk.
- Confidence: medium.
- Fix: add: "Walk gives an argument no expected type, so there `mk()` takes its bound (ledger R-705). In a program for both paths, write `mk[\ZZ64\]()`."

**C9.** `compiler.md:187`.
- Passage: "`reflect` in `NatReflect.fsi` makes a `NatParam` from a `ZZ32` known only at run time. Passed where `N[\n\]` is expected, it binds `n` at the call."
- Kind: gotcha left out.
- Problem: the old text said that such a call runs only under walk, also after the switch-over. Here, a walk-only facility sits in the compiled part, and the limit is left implicit.
- Confidence: low.
- Fix: add after the second sentence: "Such a call runs only under walk."

### references/interpreter.md

**I1.** `interpreter.md:63`.
- Passage: "On both paths, a `comprises` clause speaks of values (P-60): every value of the trait is a value of a listed type. ... So several declarations that together cover a meet serve the Meet Rule."
- Kind: makes the worker search; reads two ways.
- Problem: a both-path rule sits in walk's refusal list, and `compiler.md` has no pointer to it. The insertion also puts the clause between "It accepts them" and "it checks the overloading rules", so the second "it" can read as the clause.
- Confidence: medium.
- Fix: move the P-60 sentences to `revival-changes.md`, "Traits and objects". Leave here: "It accepts them if `comprises` clauses cover the overlap (`revival-changes.md`, "Traits and objects")."

**I2.** `interpreter.md:69`.
- Passage: "Walk reads a self-typed trait's `self` as the checker's exclusion test does (`compiler.md`, "The checker's gaps", "Overloads:"). So it loads the library's generic `+` and `-` between an array and a number beside `AdditiveGroup`'s."
- Kind: gotcha left out (the moved passage lost its limits).
- Problem: the old text named two cases where walk does not read `self` so, and refuses a valid pair of a generic function and a functional method of `T` (R-999, R-1221). Without them, a library worker expects walk to load such a pair, and the edit stops every program at load.
- Confidence: high.
- Fix: add: "In two cases it does not, and refuses a valid pair of a generic function and a functional method of `T` (ledger R-999, R-1221): where `T` is self-typed only through another self-typed trait that it extends, and where `T`'s method has static parameters of its own."

**I3.** `interpreter.md:92`.
- Passage: "On both paths, bodies define it if they are at or below its parameter types and together cover them, with `comprises` clauses read (P-147)."
- Kind: makes the worker search; gotcha left out.
- Problem: a both-path rule sits in walk's refusal list with no pointer from `compiler.md`. The checker's departure, which refuses a cover by several bodies where a method has static parameters (R-725), was dropped.
- Confidence: medium.
- Fix: move the rule to `revival-changes.md`, "Traits and objects": "**An object defines an inherited abstract method by bodies that together cover its parameter types (P-147).**" Add there: "The checker refuses a cover by several bodies where the abstract or a covering method has static parameters (ledger R-725)."

### references/library.md

**L1.** `library.md:26`.
- Passage: "A reduction whose bound does not name its parameter takes its bound, or the expected type where the bound does not fit."
- Kind: term not defined; reads two ways.
- Problem: the bullet never says that `SUM`'s bound names its parameter, nor which reductions have one that does not. Nor does it say whether this is the checker's rule or both paths'.
- Confidence: medium.
- Fix: restate: "`SUM`, `PROD`, `BIG MAX` and `BIG MIN` have a bound that names their parameter. For any other reduction, the checker takes its bound, or the expected type where the bound does not fit."

**L2.** `library.md:26`.
- Passage: "An element that does not convert to the instance then stops in `__bigOperator`, "body param 1"."
- Kind: reads two ways.
- Problem: "then" ties the stop to a join outside the bound. The old text stated it for any instance, declared or joined.
- Confidence: low.
- Fix: delete "then".

**L3.** `library.md:26`.
- Passage: "A call's argument has no expected type where the call is accepted without one."
- Kind: reads two ways.
- Problem: a worker cannot tell who accepts the call, or when an argument does get an expected type.
- Confidence: low.
- Fix: restate: "The checker gives a call's argument an expected type only where the call fails without one."

**L4.** `library.md:29`.
- Passage: "Pairs and triples are ordered by `<`, `<=`, `>`, `>=` and `CMP` only where each element type extends `StandardPartialOrder`. ... The checker orders a `List[\E\]` only where `E extends StandardTotalOrder[\E\]` (P-154)."
- Kind: gotcha left out; makes the worker search.
- Problem: a rule for every program, a checker rule among them, sits only in the library part, and `revival-changes.md` does not point to it (flag R3). Two walk departures were dropped: walk refuses numbers of two run-time types at one position, as `(1,2) < (1,2.5)` (R-1211), and walk orders every list (R-774). A walk worker's list order of `RR64` runs, then the compile refuses it.
- Confidence: medium.
- Fix: add the pointer of flag R3. Add here: "Walk refuses numbers of two run-time types at one position, as `(1,2) < (1,2.5)` (ledger R-1211). Walk orders every list (ledger R-774)."

**L5.** `library.md:40`.
- Passage: "A component's function that leaves out its return type takes the api's declaration at its parameter types. With none or several, the checker types the body."
- Kind: makes the worker search.
- Problem: a checker rule for every component sits in the library's api bullet. A compiled-test writer with an api of its own never loads this part.
- Confidence: low.
- Fix: move it to `revival-changes.md`, "Implementation limits", after "Write every parameter type".

## 4. Undefined terms

- "the revised text": `revival-changes.md:5`.
- "meet" (of two overloads): `revival-changes.md:22`.
- "`where`-clause variable" (in a `comprises` clause): `revival-changes.md:60`.
- "Not settled" (as a line's opener): `revival-changes.md:72`.
- "`BOX` operators", "`DOT` operators": `compiler.md:46`.
- "a reduction whose bound names its parameter": `library.md:26`.

## 5. The gotchas

- A library worker adds a generic function beside a functional method of a trait that is self-typed through another trait, or whose method has its own static parameters. It expects walk to load the pair, and every program stops (`interpreter.md:69`).
- A worker writes `meth(): RR64 = SUM[...]` for both paths without the static argument, and is not told to write it (`revival-changes.md:104`).
- A walk or library worker meets a size comparison and finds no rule in the section that names sizes (`revival-changes.md:54`).
- A walk, library or compiled-path worker meets a case that P-152, P-60, P-147, P-48, P-51, P-55 or P-154 decides, finds no rule in the part read whole, and explores (`revival-changes.md:7`).
- A both-path test writes `takesBox64(mk())` and fails under walk (`compiler.md:182`).
- A prelude test writes a `ZZ32` power at a negative exponent and gets 0 with no error (`compiler.md:44`).
- A worker copies a team test with a `Maybe` `if` condition, which walk runs and the checker refuses (`revival-changes.md`, "Implementation limits").
- A worker relies on promotion of a tuple's elements under walk, and gets their join (`revival-changes.md:86`).
- A worker calls `array1` at its own number type and expects a `Vector` (`revival-changes.md:80`).
- A worker orders a list of `RR64` under walk, then the compile refuses it, or compares `(1,2) < (1,2.5)` and walk refuses it (`library.md:29`).
- A worker reads a method's `where` condition on its trait's static parameters as not built (`revival-changes.md:59`).
- A worker meets `Bottom` under walk and cannot tell if its case is a known one (`SKILL.md:133`).

## 6. The count

38 flags: 5 high (R3, R9, R14, I2, C3), 14 medium (S2, R10, R11, R12, R17, R18, C2, C4, C5, C8, I1, I3, L1, L4), 19 low (S1, R1, R2, R4, R5, R6, R7, R8, R13, R15, R16, R19, C1, C6, C7, C9, L2, L3, L5). Lint hits: 0.
