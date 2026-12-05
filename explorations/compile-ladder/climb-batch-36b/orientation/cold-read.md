# Cold read of the orientation (climb-batch-36b)

Read: `CLAUDE.md`, the skill's core (`.claude/skills/fortress-repo/SKILL.md`) and `orientation.md`. I opened nothing else. Line numbers (l.N) are `orientation.md`'s.

## 1. What I would do differently, section by section

### Preamble (l.1-7)

- Read each bold sentence as a rule of this tree. A sentence with a P-N is the curator's decision, and I may cite it as one. A sentence without a P-N I build on, but I do not cite it as a decision. A sentence with a ledger row (R-N, by inference) or an F-N describes behaviour that is not settled.
- When my work meets a departure: if the rules decide the case, I write an `XXX` test that asserts the rules' answer. If they do not, I write a plain test that asserts today's behaviour and cites the row.
- A limit that opens "Until the switch-over" belongs to the compiler's library. I never fix it in the compiler's prelude.
- Before I call a disagreement a conflict, I search FACTS and POSITIONS.
- I distrust my training, old notes and team tests on three points: the number types do not nest, fixed-width arithmetic does not wrap, and walk converts arguments.
- The papers win over the specification's early text (P-26). The Working Draft is `Specification-1.0-frozen/`, and Appendix I keeps the original text of each rule that changed.
- Limits: the text never says that R-N is a ledger row's id, and the duty to write tests has no stated trigger (2.13, 2.15).

### Dispatch and overloading (l.9-24)

- Overloads may differ only in the bounds of their static parameters (P-45). I judge them on declared domains, and I check the more specific return type at every instance, not at one.
- Two generic overloads exclude each other when a shared generic type at one position ties their static arguments together, because a value has only one instance of a generic type. A parameter left free defeats exclusion, and both paths refuse the pair. Where a parameter is a whole parameter type, a tuple element or a member of a union or intersection, the exclusion test reads it as the meet of its bounds. Inside a static argument it stays a parameter (P-157).
- I never rely on declaration order under walk. "Cannot unify" from a trait's generic method means that an argument is outside a bound.
- Walk's load check is not proof that a program is valid, and it is not the verdict. Before I change code to satisfy it, I look the case up in `interpreter.md`.
- Functional methods with equal parameter types are duplicates, whatever position `self` takes. One trait may not hold an abstract and a concrete method at the same types. An object that gets an abstract functional method from one trait and its body from another must declare the method itself (P-149). Scala allows this combination; Fortress does not.
- When a program's trait declares a functional `+`, `-`, `MIN` or `MAX`, I add `excludes { Number }`, or `excludes { HasRank }` if the trait extends `Number`, or I declare the operator in an object. Without this, walk refuses the program at load with "fails the Meet Rule". The checker accepts the pair across components (R-918), so a test that only compiles would miss it.
- Limit: the text does not say what walk does with the duplicate where `self` changes position (2.7).

### Traits and objects (l.26-64)

- No type of mine extends two instantiations of one generic trait. The checker refuses that; walk runs it. Under walk I do not overload on `Tg[\3\]` against `Tg[\4\]` (R-416). I copy no specification example marked "Not allowed".
- Several declarations that together cover a meet satisfy the Meet Rule, with `comprises` clauses taken into account (P-60). Walk checks extenders only against the clauses of the main component (R-551).
- `override` marks only a wider declaration that overrides narrower inherited ones. To replace a method at the same parameter types, I redeclare it without `override`. Both paths refuse a Java-style `override`.
- An object implements an inherited abstract method with one body at its full parameter types, or with several bodies that together cover them. Where static parameters take part, I use one body (R-725). Walk does not check generic objects (R-665).
- In a self-typed trait, `self` has the type `T[\X\]` meet `X`, and only an `A` may extend `T[\A\]`. In compiled code, a `typecase` that returns `self` in one arm and another value in another arm fails verification (R-1070). I bind `self` there as `do r: X = self; r end`. Before a compiled program relies on a body of `T` that calls a method on an `X`, I write a compiled test of it (R-1052).
- When an object redeclares an abstract dotted method of a self-typed `T` at the same parameter types, I give it `T`'s return type with the object substituted for `X`, or I declare both as getters (R-1094). I expect walk to refuse valid pairs in two cases: `T` is self-typed only through a parent, or the method has static parameters of its own (R-999, R-1221).
- For a generic over an indexed type, I write `I extends Index`, though not for code that must compile against the compiler's prelude (2.1). Only `ZZ32` among the integers extends `Index`. A tuple of `Index` types is an `Index`, `()` is not, and `Range` excludes `Index`. `f(Index)` beside `f((ZZ32, ZZ32))` overlap. On the checker, I pass a tuple expression only at a parameter of type `I extends Index` (R-805).
- I compare pairs and triples only when every element type extends `StandardPartialOrder`. Under walk, I do not mix number types at one position (R-1211). Compiled, a `List[\RR64\]` has no `<` (P-154).
- A value object without its own `=` compares by `SEQV`, so strings inside it compare by identity. I give such an object an `=`, or I compare its parts. Tuples longer than three also fall back to `SEQV` (R-923). `≡` (`EQV`) works on booleans only; strict equivalence is `SEQV` (`===`). A test of identity against text needs computed strings: literals and `||` of literals are one object.
- Limit: l.22 settles inherited bodies for functional methods only (2.8).

### Static parameters, `where` clauses and sizes (l.66-85)

- A type parameter that a call does not fix takes its bound; the checker narrows that bound by the expected type. Under walk, a parameter whose bound names itself prints as `OPEN`, and the three listed cases get `Bottom` (R-591, R-612, R-587). In those cases I would write the static arguments. That fix is my inference; the text names no fix.
- Under walk, I write `mk[\ZZ64\]()` where a generic call as an argument needs the context of the enclosing call (R-705).
- I use only the three `where` forms, and nothing of mine relies on a `where` condition at run time:
  - walk and the compiled runtime apply a conditional extension without its condition (R-774);
  - walk runs a dotted call that breaks a method's condition (R-777);
  - the code generator emits no code for a declaration's own `where` clause.
  No compiled function or method of mine introduces `where [\nat n\]` (R-867). The checker reads any other `extends ... where` as unconditional, without a message.
- Sizes are equal only when written alike after numeral arithmetic, so I write each product in one order. Size exponents stay at or below 4096, except for bases 0, 1 and -1, and are never negative. A static parameter may equal a numeral, so a `typecase` arm at `N[\0\]` is reachable.
- Run-time sizes from `reflect` work only under walk, also after the switch-over. In compiled code, I never pass a value of a trait whose `comprises` clause has a `where` where a listed type is expected (R-1173).

### Numbers (l.87-116)

- I never write `Int`, `Long`, `Float`, `BigNum` or `UnsignedLong`; their replacements are `ZZ32`, `ZZ64`, `RR64`, `ZZ` and `NN64`. My `typecase` catch-all is `x: Any =>`. A misspelled type in a tuple arm becomes a silent binder (R-1064).
- I extend no number type. A program's own number type goes below `Number` and declares a generic numeral coercion with a `where` clause, plus the `RadixPointNumeral` form for numerals with a radix point. Because coercions do not chain, a folded constant such as `10/20` also needs a coercion from its default type, here `coerce(q: QQ)`. I write a numeral type only as the parameter type of a coercion or an operator. A coercion's value is computed once per site where the numeral is written, so a coercion must have no side effects.
- A numeral converts at a typed binding, an assignment, a field, a parameter and a declared return type. Anywhere else it takes its default (`ZZ32`, `ZZ64` or `ZZ`, or `RR64` with a radix point), and the default sticks: after `x = 0.1`, `x` is an `RR64`.
- An expression of numerals alone folds exactly before the checker runs:
  - `2147483647 + 1` does not overflow;
  - `0.1 + 0.2 = 0.3` is true;
  - `1/1000` is a `QQ`.
  In model code I would write `lr: RR64 = 0.001`. A test of run-time arithmetic needs a typed variable operand.
- Walk converts arguments at calls, bindings and assignments by their run-time value. It does not convert at a declared return type (R-387) or convert a function argument from its arrow type (R-1083). A generic call promotes to the narrowest type that all its arguments coerce into, but under walk tuples and varargs take their join. "Ambiguous coercion" means that several declarations apply only by coercion and none is more specific.
- A numeral can reach a more specific overload through its coercion: `k(5)` runs `k(x: NN32)` beside `k(x: Any)`.
- The getters (`asZZ32` and the rest) check the value; `narrow`, `widen`, `signed`, `unsigned` and `big` wrap silently. On a `ZZ` value I write `z.asZZ32`, not `narrow(z)`.
- `Number` declares nothing, so generic code over `T extends Number` can do no arithmetic. I declare such a function once for each number type. `=` between number types with no coercion between them answers `false` without an error, so I convert first with `asRR64`.
- An integer `^` with a negative exponent raises. For a fraction I write `2.0^(-1)`, or a `QQ` base.
- `/` on two integers answers a `QQ`. I use `DIV`, which truncates toward zero, or I make one operand a float. A `ZZ64` operand needs `asRR64`.
- A program that compiles against the compiler's prelude avoids its limits: no `QQ`, no `Index`, `/` only at `RR64`, a short list of getters, and powers at a few types only. I fix none of them.

### Reductions and comprehensions (l.118-130)

- I write the static argument of `SUM`, `PROD`, `BIG MAX` and `BIG MIN` wherever the value goes to a method's return type, a field, a top-level variable or an assignment. At those places the two paths choose different types (R-1008).
- I always write both static arguments of `BIG MIN_MAX` (R-1007).
- Under walk, an untyped empty `SUM` gives the integer 0 (R-716), and a comprehension nested in another clause form takes its elements' run-time types (R-717).
- A reduction of my own that has no identity declares `simpleJoin` at `R`, never at `Any` or untyped. I copy nothing from the team's tests here.
- Limit: the text does not say what `BIG MAX` over an empty generator answers.

### Implementation limits (l.132-136)

- I never use a `Maybe` as an `if` condition.
- I write every parameter type. A return type may be left to the api's declaration.

## 2. Passages that send a worker wrong, read two ways, or use a term the core does not give

2.1 **`Index` and the compiler's prelude (l.48; medium-high).** l.48 says "in your own generic over such a type that runs under walk ... write `I extends Index`". It also says "Until the switch-over, the compiler's prelude declares no `Index`, so a program that names it does not compile". A program meant for both paths today, under walk and under a default `fortress compile`, cannot follow both sentences, and the text does not say which one wins: leave out the bound, or compile with `FORTRESS_LIBRARY=one`. The same paragraph says "Walk runs the code without the bound", which undercuts the walk half of the rule. The real reason to write the bound is the checker reading the interpreter's library.

2.2 **"The compiler's prelude declares no `QQ`" (l.89; high that it breaks the convention, medium that it misleads).** This is a limit of the compiler's library, but the sentence does not open "Until the switch-over", against the convention that l.7 sets. Its consequences are left open: l.101's "under walk `lr = 1/1000` is a `QQ`" does not say what the compiled path does with the same line.

2.3 **"declares `/` only at `RR64`, so a compiled `7 / 2` is a static error" (l.116; medium).** By l.101, `7 / 2` folds before the checker runs, so no `/` declaration is ever consulted. The error must come from the default type of the `QQ` constant, which the prelude lacks. The "so" names the wrong cause. It also leaves open whether `x: RR64 = 7 / 2` compiles: by l.101 it should, because the constant converts at `RR64`.

2.4 **Undefined name in a tuple arm (l.91; medium-high).** The text says "on both paths, ... an undefined name is still read as a binder that takes any element". It then says "Compiled, with an `Any` selector, the checker refuses that arm: ... unreachable." The two sentences read as a contradiction, and nothing says why an arm that binds any element is unreachable. A worker cannot tell whether compiled code is safe from the silent binder.

2.5 **Where `asRR64` exists (l.112 against l.116; medium).** l.112 says "Each of the eight number types converts into `RR64` by its own getter", with no path named. l.116 calls `asRR64` "the one library's getter", which implies that the compiler's prelude lacks it, and l.110 lists only integer getters for the prelude. A worker cannot tell whether code compiled against the prelude may call `asRR64`, or on which types.

2.6 **"so it loads such a pair in the library and in a program's own component" (l.43; medium).** "Such a pair" can mean the library's generic `+` and `-` beside `AdditiveGroup`'s, from the sentence before. It can also mean the object's redeclaration of `T`'s method under R-1094, from earlier in the paragraph. Which one it means decides whether a program's own trait that copies the library's pattern loads under walk. That matters for the fix that l.24 gives.

2.7 **Walk and the `self`-position duplicate (l.19; low-medium).** The bold rule says only that "the checker refuses `f(self, y: S)` beside `f(x: S, self)`", while the bullets below it say "both paths". Walk's verdict on the first case is missing, so a worker cannot predict walk's load.

2.8 **Inherited bodies (l.22 against l.34; low-medium).** l.22 refuses a functional body inherited from another trait. l.34 says that bodies covering the abstract method suffice, without saying whether inherited bodies count. For dotted methods, the rule reads two ways.

2.9 **"takes its bound, or the expected type where the bound does not fit" (l.122; medium).** "Does not fit" does not say what: the expected type, or the body's type? The paragraph alternates between the checker and walk, so it is also unclear which path this sentence describes.

2.10 **"lists `T` first in its `extends` clause" (l.41; low-medium).** The word "first" invites the reading that other positions are covered by tests and safe. The action, to write a compiled test, should hold whatever the position.

2.11 **"as `a = 0` for `a: Any`" (l.107; low-medium).** In the same section, `n = 3000000000` and `x = 0.1` are bindings, and the core says `x = e` declares a variable. Here `a = 0` is a call of the equality operator. Read as a binding, the sentence states something false. Write "the comparison `(a = 0)`".

2.12 **"It is a `ZZ` only where nothing fixes a type" (l.99; low-medium).** "It" means a static argument of the coercion, such as `v`, used as a value. Read as "the numeral", the sentence contradicts l.97, where a numeral defaults to `ZZ32`. The two default rules differ: a numeral takes the narrowest of `ZZ32`, `ZZ64` and `ZZ`, while a numeral type's number takes `ZZ`. They deserve one explicit sentence each.

2.13 **Building on sentences, and when to test (l.5 and l.7; low).** "Build on a sentence without one" covers sentences that cite a ledger row too, and l.7 calls those unsettled. l.7's "Where the rules decide the case, assert their answer in an `XXX` test" names no trigger. It can be read as a duty to write a test for each departure that a worker reads, rather than for each departure that the worker's task meets.

2.14 **Names of the libraries (low-medium).** The text uses "compiler's library", "compiler's prelude", "the one library" (l.116 only) and "the interpreter's library". The core says that the prelude is three files of the compiler's library. l.7 says the limits belong to "the compiler's library" but forbids a fix only "in the compiler's prelude", so a reader may wonder whether a fix elsewhere in the compiler's library is allowed. l.116's "the one library" is the only use of that name; everywhere else the text says "the interpreter's library".

2.15 **Terms that the core does not give** (my confidence that a cold reader stalls):
- R-N as the id of a ledger row (medium). l.5 and l.7 name P-N and F-N, but never R-N, though the text cites 45 distinct rows.
- An `XXX` test and "the `XXX` prefix" (low-medium). The core names "XXX expected failures" only in its description, and the text does not say what carries the prefix: the file name, or the test's name.
- A `comprises` clause that lists only `...` (l.38; medium). The text never explains it, yet it decides whether a trait is self-typed.
- `N[\n\]` (l.83, l.85; low-medium). The type is never introduced.
- `0#n` (l.120 onward; low). The range syntax is never explained, and the examples' results depend on how many elements `0#4` has.
- `StandardPartialOrder`, `StandardTotalOrder`, `Unordered`, `CMP`, `LexicographicOrder`, `AssociativeReduction`, `simpleJoin` and `BIG //` (low). These are library names; the text explains most of them by their role.
- "Count stage" (l.48; low). The core uses the term but never says that it is a stage of the gate.

2.16 **Placement (low-medium).** `Index`, the ordering of pairs and equality (`SEQV`) sit under "Traits and objects". A worker who scans the headings for equality or indexing will not find them. The core also cites this part's section as "Static parameters", while the heading reads "Static parameters, `where` clauses and sizes".

2.17 **The core is narrower on the Meet Rule (l.30; low).** The core's "or a third covers their meet" reads as one declaration. l.30 allows several declarations that cover the meet together.

## 3. Repair history, or detail that changes no action and prevents no misunderstanding

- **The F-N sentence (l.7; high).** "A departure that cites a FACTS entry (F-N) in place of a row is known too..." No sentence in this file cites an F-N; a search finds none. Here it changes nothing.
- **The library's validity (l.43; medium).** "With the reading of the exclusion test and the bounds that the test reads ..., the library's generic `+` and `-` between an array and a number are valid beside `AdditiveGroup`'s own." This sentence justifies the library; it asks no action of a worker.
- **Walk's future (l.134; medium).** "Walk will run the checker only after the switch-over (P-12)." This is a plan for the future, and the core already says that walk switches the checker's phase off.
- **The core restated (medium).** Three passages repeat the core and add no action:
  - l.68's opening: a parameter takes its bound, `OPEN` stays open, and every value passes it;
  - l.122's account of walk's instantiation: a local variable's type, a function's return type, else the join;
  - l.134's "Walk has no static types".
  Trimming each to what it adds would keep its new content: `Bottom`, which places do not direct a reduction, and `Maybe` as a condition.
- **"Still" (l.68, l.91; low).** "Walk still gives `Bottom`" and "is still read as a binder" carry repair history: they imply a fix that covered other cases. Removing "still" loses nothing. In l.50 and l.130, "still" is logical and should stay.
- **The Working Draft's old rules (l.11, l.50; low).** "The Working Draft forbids such pairs" and "The Working Draft lets no trait type hold a tuple" are history of the specification. They help only someone reading the frozen draft, which l.5 already marks as unrevised.
- **Where R-1052's coverage ends (l.41; low-medium).** "That lists `T` first in its `extends` clause" changes no action (2.10).
- **How `NatParam` is declared (l.85; low).** "`NatParam` is declared `comprises { N[\n\] } where [\nat n\]`, which lists a type at a `where`-clause size" explains the mechanism; the action is in the sentences after it.
