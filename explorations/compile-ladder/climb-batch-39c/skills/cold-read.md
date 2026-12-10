# Cold read: fortress-repo, climb batch 39c

Base `8ea78b8dc`, head `294810ecb2`. I read the parts that the task names: `SKILL.md`, and `references/compiler.md`, `gate.md`, `interpreter.md`, `library.md` and `revival-changes.md`. The writer's commits also change `references/sources.md` (38 lines added). The task does not name that part, and `SKILL.md` tells workers not to load it, so I did not read it.

## 1. The lint's output

Command, from `/home/user/fortress`: `python3 explorations/coordinator/tools/skills-lint.py --since 8ea78b8dc` with the six parts. Exit 1.

```
.claude/skills/fortress-repo/references/revival-changes.md:3: register: semicolon: A sentence without one states a fact of the tree; build on it.
.claude/skills/fortress-repo/references/revival-changes.md:5: register: long25: [29 words] The team's later decision wins over its earlier one (P-26), so the type papers (`Papers/`) win over the Working Draft, and the revival revises `Specification/` to follow them.
.claude/skills/fortress-repo/references/revival-changes.md:11: register: long25: [33 words] Until the switch-over, a compile without it checks against the compiler's prelude, which lacks rules of "Numbers" and "Traits and objects", among them `QQ`, `Index`, `=` over `Any` and `/` except at `RR64`.
.claude/skills/fortress-repo/references/revival-changes.md:11: register: clause_stack: [which, except] Until the switch-over, a compile without it checks against the compiler's prelude, which lacks rules of "Numbers" and "Traits and objects", among them `QQ`, `Index`, `=` over `Any` and `/` except at `RR64`.
.claude/skills/fortress-repo/references/revival-changes.md:17: register: noun_of: [one instantiation of] A value has at most one instantiation of a generic type, so `o[\T\](x: P[\T\], b: Box[\T\])` beside `o[\T\](x: Q[\T\], b: Box[\T\])` is valid where `P[\T\] excludes { Q[\T\] }`.
.claude/skills/fortress-repo/references/revival-changes.md:19: register: so_open: [So] So beside `opr +(self, other: S)` in a trait `S`, a top-level `opr +(a: V, b: V)` for a subtype `V` of `S` is refused.
.claude/skills/fortress-repo/references/revival-changes.md:64: register: long25: [27 words] If no declaration of `f` applies to `f(g(x))` as written, `g(x)` takes as its expected type, in turn, each declaration's parameter type at its position (P-51).
.claude/skills/fortress-repo/references/revival-changes.md:70: register: clause_stack: [which, where] conditional extension, an `extends` entry under a `where` clause of constraints `T extends SomeTrait` alone, which holds only where they hold;
```

All eight hits are in `revival-changes.md`. The other five parts have none.

## 2. What I would do differently, section by section

- `SKILL.md`, "Parallelism and mutable state" (:124): I would rely on a compiled `atomic` block to track the outer mutable variables and the object `var` fields that it reads or writes. I would not expect it to track a variable declared inside the block. The part does not say what happens to a block-local variable that a task inside the block names, and `compiler.md`:107 says something else (flag 1).
- `compiler.md`, "What the code generator does" (:97): I would expect a numeral coercion to run once in the static initializer at a place whose type names no type parameter. At a place whose type names one, I would expect it to run once for each instantiation, when the place is first evaluated. I cannot tell whether the next sentences (output before the first line, a raise before `run()`) still hold in the second case.
- `compiler.md`, "The runtime" (:107): I would know that a mutable local that nothing captures skips the transaction check, and I would look in `VarCodeGen.LocalMutableVar` if an `atomic` block mistracks a local. I cannot tell which accesses "ask".
- `compiler.md`, "Traps of the compiled path" (:150-151): Against the prelude, I would write `i.asRR64()` to convert a `ZZ32` value into an `RR64`. The size trap is gone, so I could no longer tell what a compiled `nat` parameter of 2^31 or more gives.
- `compiler.md`, "The checker's gaps" (:174, :177): I would expect the checker to count a `where`-clause constraint as a bound in its exclusion test, and to accept overloads whose bounds meet only at `Bottom`. In an inheritance diamond, I would expect a redeclared self-typed method to run from the redeclaring trait. I would assert these answers in plain tests, not `XXX` tests.
- `gate.md`, "The steps" (:40): Nothing changes. A failure in the three suites makes the gate red, and no test is named as an exception.
- `interpreter.md`, "How walk evaluates a program" (:25, :37, :43, :45): I would expect walk to prefer a declaration whose domain lies inside a generic one's where the overloads apply only by coercion, so the old 'Ambiguous coercion' case runs. I would expect a failed `tryatomic` inside `atomic` to fail by itself, and a numeral body to convert to its declared return type except in a function expression. I would cite R-387 for sizes of 2^31 or more. The part does not define `tryatomic`.
- `interpreter.md`, "What walk checks" (:89, and a bullet that the change removed): I would expect walk to load a top-level function that is more specific than a functional method of its name, except where both the function and the trait have static parameters. I would expect walk to load the pair that the removed bullet described. The part names no action to take.
- `interpreter.md`, "Natives" (:153): I would not assert that `ilkName` gives `FlatString` or `Ratio` under walk. The part does not define `ilk`, and it does not say whether `String` is the rule's answer.
- `library.md`, "The curator's decisions on the library" (:24): I would expect the compiled path to compute a numeral coercion at a generic place the first time the place runs, as walk does. `compiler.md`:97 says that it runs once for each instantiation.
- `revival-changes.md`, introduction (:3, :5, :7, :11): I would let the papers win over the Working Draft, and I would explore each case that the record does not settle. I cannot tell what to do when `Specification/` disagrees with a paper.
- `revival-changes.md`, "Dispatch and overloading" (:15, :17, :19): I would not declare a top-level function that is more specific than a functional method of its name, even in the same component. I would know that only the checker refuses it. The part does not say what to write instead.
- `revival-changes.md`, "Static parameters, `where` clauses and sizes" (:64, :70, :77): The wording changes, and my actions stay the same.
- `revival-changes.md`, "Numbers" (:84, :94): I would treat the binding of an undefined name in a tuple arm as walk's defect. I would expect `^` to fold only within a limit that the part does not name.
- `revival-changes.md`, "Implementation limits" (:122): The wording changes, and my actions stay the same.

The second question found no repair history. The passages at `compiler.md`:174 and :177 say that a former gap is closed. Each one prevents a misunderstanding, so I did not flag them for deletion.

## 3. The flags

### SKILL.md

1. **:124**. "Inside an `atomic` block, the compiled code tracks each mutable variable declared before the block that the block reads or writes. An object's `var` field is one."
   - Kind: a sentence that reads two ways, and a gotcha.
   - Problem: "declared before the block that the block reads" parses two ways. "Before" also disagrees with `compiler.md`:107, where the test is whether the block encloses the declaration, and where a block-local variable that a closure or task names is tracked. So a worker who writes a task inside the block over a block-local variable takes that variable as untracked.
   - Confidence: medium.
   - Fix: restate. "Inside an `atomic` block, the compiled code tracks each mutable variable and each object `var` field that the block reads or writes. The exception is a local declared inside the block that no closure, local function or task names (`references/compiler.md`, "The runtime")."

### references/compiler.md

2. **:97**. "once for each place of the numeral"
   - Kind: register (a coined phrase).
   - Problem: "place of the numeral" is vaguer than "place where the numeral is written", which it replaced. A worker can read it as one run for each numeral value.
   - Confidence: low.
   - Fix: restate as "once for each place where a numeral is written".

3. **:97**. "Where the place's type names a type parameter, it runs once for each instantiation, at the place's first evaluation."
   - Kind: a sentence that reads two ways.
   - Problem: A worker cannot tell whether it runs at the place's first evaluation overall, or at the first evaluation under each instantiation.
   - Confidence: medium.
   - Fix: restate. "Where the place's type names a type parameter, it runs the first time that the place is evaluated at each instantiation."

4. **:97**. "So a coercion's output comes before the program's first line, and the parallel parts of a coercion's body run one after another there. A coercion that raises stops the program before `run()`."
   - Kind: a gotcha (the change makes the text wrong).
   - Problem: These sentences now hold only for the static initializer. At a place whose type names a type parameter, the coercion runs inside `run()`. So its output comes among the program's own output, and its raise happens during the run. A worker who tests such a coercion expects the opposite.
   - Confidence: high.
   - Fix: restate the two sentences for the static initializer only ("There, a coercion's output comes before the program's first line ... A coercion that raises there stops the program before `run()`."). Then add one sentence for a place whose type names a type parameter: when its output appears, and whether a `catch` around the place sees its raise.

5. **:107**. "A mutable local that no closure, local function or task names is the exception (`VarCodeGen.LocalMutableVar`)."
   - Kind: a sentence that reads two ways.
   - Problem: The sentence before it is "So the transaction tracks the variables that the block touches." So "the exception" reads as an exception to the tracking. The next sentences show that it is an exception to the call of `BaseTask.inATransaction()`.
   - Confidence: medium.
   - Fix: restate. "The generated code does not call `BaseTask.inATransaction()` for a mutable local that no closure, local function or task names (`VarCodeGen.LocalMutableVar`)."

6. **:107**. "Elsewhere it goes to the cell, and asks only where an `atomic` block of its scope names the local."
   - Kind: register (a thing is the subject of "asks"), and a sentence that reads two ways.
   - Problem: "asks" has no object, and its subject is the access. A worker cannot tell what is asked, or whether an access outside every `atomic` block can reach the transaction.
   - Confidence: medium.
   - Fix: restate. "Elsewhere the access goes to the cell. The generated code calls `BaseTask.inATransaction()` before the access only where an `atomic` block in the local's scope names the local."

7. **:150**. "Numerals and sizes depart from `revival-changes.md`, "Numbers" and "Static parameters, `where` clauses and sizes", in this way:"
   - Kind: a gotcha (the change makes the text wrong).
   - Problem: The size bullet is gone, so no item concerns sizes or the second section that the lead-in names. The lead-in now opens a list of one item, and that item is a gap of the prelude, not of numerals. A worker who looks here for the compiled path's size departures finds none. The worker also cannot tell what a compiled `nat` parameter of 2^31 or more now gives.
   - Confidence: high.
   - Fix: delete the lead-in. Move its item into the list of "The compiler's prelude, until the switch-over": "It converts into `RR64` only an `RR32` and a numeral, and into `RR32` only a numeral. So a `ZZ32` value where an `RR64` is expected is refused (ledger R-442). Write `i.asRR64()` for a `ZZ32` value `i`. It declares no `isInfinite`."

8. **:174**. "A `where` clause's constraint on the own static parameter of a function or method counts as a bound there"
   - Kind: register (a coined phrase).
   - Problem: The phrase "the own static parameter of a function or method" is awkward, and "there" is far from its referent, the exclusion test.
   - Confidence: low.
   - Fix: restate. "In this test, the checker also counts a `where`-clause constraint on a function's or method's own static parameter as a bound of that parameter (`OverloadingChecker.boundedStaticParameters`)."

9. **:174**. "The pair is valid, since no static argument is `Bottom` (P-48)."
   - Kind: a sentence that reads two ways.
   - Problem: A worker can read it as "no argument of these two calls is `Bottom`", and not as "`Bottom` is never a static argument".
   - Confidence: low.
   - Fix: restate. "The pair is valid: `Bottom` is never a static argument (P-48), so `Box[\Bottom\]` lies in neither domain."

10. **:174**. "as having no instance"
    - Kind: register (one word for one thing).
    - Problem: `revival-changes.md` now says "instantiation" in this sense, and so does :97. A worker can read "instance" here as a value.
    - Confidence: low.
    - Fix: restate as "as having no instantiation".

11. **:174, :177**. "(`compiler_tests/ExclusionExcludingBoundsBox`)", "(`compiler_tests/TraitMethodDiamondRedeclaredGenericCompiled`)"
    - Kind: a claim that a worker could not check without a search.
    - Problem: These two citations have no extension. The part's other test citations have one. So a worker must list the folder to find whether the test is a `.fss` or a `.test` file.
    - Confidence: low.
    - Fix: add the extension to each.

12. **:177**. "Where an object reaches the method along two paths, one through that trait, both paths run the lower trait's declaration"
    - Kind: a sentence that reads two ways, and a term that is not defined.
    - Problem: In one sentence, "paths" means first lines of inheritance and then walk and the compiled path. "The lower trait" is not named.
    - Confidence: high.
    - Fix: restate. "Where an object inherits the method along two lines of inheritance, one through the redeclaring trait, walk and the compiled path both run that trait's declaration (`compiler_tests/TraitMethodDiamondRedeclaredGenericCompiled`)."

### references/interpreter.md

13. **:25**. "With coercion, it also takes a declared domain that lies strictly inside a generic declaration's as the more specific."
    - Kind: a sentence that reads two ways.
    - Problem: "With coercion" can mean "where any argument converts" or "where the overloads apply only with coercion". Also, a declaration is more specific, not a domain.
    - Confidence: medium.
    - Fix: restate. "Where the overloads apply only with coercion, it also takes a declaration whose declared domain lies strictly inside a generic declaration's as the more specific."

14. **:37**. "Walk runs a `tryatomic` inside an `atomic` block as a nested transaction"
    - Kind: a term that is not defined.
    - Problem: The skill does not define `tryatomic`, `abort()` or `TryAtomicFailure`. A Java or Scala worker does not know what `tryatomic` does outside an `atomic` block, or how it differs from `atomic`.
    - Confidence: high.
    - Fix: define the terms where they are first used, from the specification. A candidate for the writer to check: "`tryatomic e` runs `e` once as a transaction and throws `TryAtomicFailure` if the transaction cannot commit. `atomic e` retries in that case. `abort()` ends the innermost transaction."

15. **:37**. "A test that counts the attempts of such a `tryatomic` counts its successes and its `TryAtomicFailure`s together (`tests/nestedTransactions3.fss`)."
    - Kind: a sentence that reads two ways.
    - Problem: It reads as a description of one test or as a rule for tests. A worker cannot tell whether to count attempts this way.
    - Confidence: medium.
    - Fix: restate. "To count the attempts of such a `tryatomic` in a test, add its successes to its `TryAtomicFailure`s, as `tests/nestedTransactions3.fss` does."

16. **:43**. "(ledger R-387)"
    - Kind: a claim that a worker could not check.
    - Problem: :45 cites R-387 for another defect, a body that is not converted to its return type. A worker who looks up the size case in the ledger can find a row about the other defect.
    - Confidence: low.
    - Fix: confirm the row. If R-387 holds only one of the two defects, cite the correct row at the other.

17. **:45**. "A body is not converted by coercion to its declared return type, except a numeral outside a function expression (ledger R-387, R-1384)."
    - Kind: a sentence that reads two ways.
    - Problem: The sentence puts one exception inside another. It does not say plainly that a numeral body of a function expression is not converted, and it does not say which row holds which case.
    - Confidence: medium.
    - Fix: restate as two sentences, and cite each row at its own case. "Walk does not convert a body to its declared return type by coercion (ledger R-…). A numeral body converts, except in a function expression, as `fn (): Wide => 3` (ledger R-…)."

18. **:46-47**. The last line of the list, then "## Where a fix of walk belongs"
    - Kind: layout. This kind is not in the brief's list.
    - Problem: The change deleted the blank line between the list and the heading. Most renderers still show the heading, but in the raw text the heading runs into the list.
    - Confidence: low.
    - Fix: add the blank line back.

19. **:89**. "It loads a top-level function more specific than a functional method of its name, with one exception (ledger R-1385). Where both the function and the trait have static parameters, it refuses the function"
    - Kind: a sentence that reads two ways, and a reference with no antecedent.
    - Problem: "The trait" has no antecedent in the bullet. The row is cited after "with one exception", so a worker can take R-1385 as the row of the exception and not of walk's defect.
    - Confidence: medium.
    - Fix: restate. "It loads a top-level function more specific than a functional method of its name (ledger R-1385). Where both the function and the trait that declares the method have static parameters, it refuses the function: …"

20. **:153**. "Walk's `ilk`"
    - Kind: a term that is not defined.
    - Problem: The skill defines neither `ilk` nor `ilkName`. A Java worker would guess that `ilk` works like `getClass()`, and the passage says that it does not.
    - Confidence: high.
    - Fix: define the terms where they are first used. A candidate for the writer to check: "`x.ilk` gives the run-time type of `x`, and `x.ilkName` gives that type's name as a string."

21. **:153**. "Walk's `ilk` names a string's object, as `FlatString`, by its trait `String`, and a `Ratio` by `QQ`"
    - Kind: a gotcha, and register (a thing is the subject of "names").
    - Problem: The passage does not say whether `String` is the rule's answer or a defect of walk, or what the compiled path gives. A worker who tests `ilkName` cannot choose between a plain test and an `XXX` test.
    - Confidence: medium.
    - Fix: restate. "Under walk, `"Hello".ilkName` is `String`, not `FlatString`, and the `ilkName` of a `Ratio` is `QQ`." Then add one sentence that says whether this is the rule and what the compiled path gives.

22. **:153**. "`glue/prim/ObjectPrims.java`"
    - Kind: a claim that a worker could not check without a search.
    - Problem: `SKILL.md` puts the skill's Java paths under `ProjectFortress/src/com/sun/fortress/`, and this part puts the glue classes in `interpreter/glue/prim/` (:127, :157). Read from that root, this path is missing `interpreter/`.
    - Confidence: low.
    - Fix: write `interpreter/glue/prim/ObjectPrims.java`.

### references/library.md

23. **:24**. "Walk computes it at the place's first run. The compiled path does the same if the place's type names a type parameter."
    - Kind: a gotcha (the parts disagree).
    - Problem: `compiler.md`:97 says that at such a place the compiled path runs the coercion once for each instantiation. This part says that the compiled path does as walk does, which is one run at the place's first run. A worker who tests a generic place at two instantiations expects one run from this part and two runs from the other.
    - Confidence: medium.
    - Fix: restate, in the words of `compiler.md`:97. "The compiled path computes it when the class loads. Where the place's type names a type parameter, it computes it the first time that the place runs at each instantiation." Say also whether walk computes it once for each place or once for each instantiation.

24. **:24**. "At such a type, the factories `array1` and `array2` give a plain array"
    - Kind: a sentence that reads two ways (the change made it so).
    - Problem: The new sentences put "the place's type names a type parameter" between this sentence and its referent, which is a program's own number type.
    - Confidence: medium.
    - Fix: restate. "At a program's own number type, the factories `array1` and `array2` give a plain array, not a `Vector` or a `Matrix`."

### references/revival-changes.md

25. **:3**. "A sentence without one states a fact of the tree; build on it."
    - Kind: a lint hit (semicolon).
    - Problem: The change joined two sentences with a semicolon.
    - Confidence: high.
    - Fix: restate. "A sentence without one states a fact of the tree. Build on it."

26. **:5**. "The team's later decision wins over its earlier one (P-26), so the type papers (`Papers/`) win over the Working Draft, and the revival revises `Specification/` to follow them."
    - Kind: a lint hit (long25), and a sentence that reads two ways.
    - Problem: The sentence has 29 words. A worker who finds `Specification/` and a paper in disagreement cannot tell from "the revival revises" what to do: follow the paper, edit the specification, or explore.
    - Confidence: high.
    - Fix: restate as three sentences. "The team's later decision wins over its earlier one (P-26). The type papers (`Papers/`) therefore win over the Working Draft. The revival revises `Specification/` to follow the papers." Then add the action that the writer intends for a disagreement that is still in the text.

27. **:7**. "If the record does not settle the case, explore it."
    - Kind: a sentence that reads two ways.
    - Problem: "The case" can refer to the departure just named, and a rule here settles that departure. The change also dropped "a rule here", so a worker can explore a case that this part decides because the record does not hold it.
    - Confidence: low.
    - Fix: restate. "If neither a rule here nor the record settles a case, explore it."

28. **:11**. "Until the switch-over, a compile without it checks against the compiler's prelude, which lacks rules of "Numbers" and "Traits and objects", among them `QQ`, `Index`, `=` over `Any` and `/` except at `RR64`."
    - Kind: lint hits (long25, clause_stack), and a sentence that reads two ways.
    - Problem: The sentence has 33 words and two stacked clauses. Its list puts types beside rules. "`/` except at `RR64`" can mean that the prelude has no `/` except at `RR64`, or that it lacks the rule for `/` except at `RR64`.
    - Confidence: high.
    - Fix: restate. "Until the switch-over, a compile without the variable checks against the compiler's prelude. The prelude lacks some rules of "Numbers" and "Traits and objects". It declares no `QQ`, no `Index` and no `=` over `Any`, and it declares `/` only at `RR64`."

29. **:15, :17**. "instantiation"
    - Kind: register (one word for one thing).
    - Problem: These lines now say "instantiation". `interpreter.md`:77 states the same rule with "instance" ("a value has at most one instance of a given generic type"), and `compiler.md`:174 and `interpreter.md` use "instance" in this sense too. A worker can take the two words for two things.
    - Confidence: low.
    - Fix: use one word in the passages that state the same rule. Alternatively, say once in `SKILL.md` that "instance" of a generic declaration means its instantiation.

30. **:17**. "A value has at most one instantiation of a generic type, so `o[\T\](x: P[\T\], b: Box[\T\])` beside `o[\T\](x: Q[\T\], b: Box[\T\])` is valid where `P[\T\] excludes { Q[\T\] }`."
    - Kind: a lint hit (noun_of).
    - Problem: "Has … one instantiation of" is a noun chain. A value belongs to an instantiation. It does not have one.
    - Confidence: high.
    - Fix: restate. "No value belongs to two instantiations of one generic type. For example, `o[\T\](x: P[\T\], b: Box[\T\])` beside `o[\T\](x: Q[\T\], b: Box[\T\])` is valid where `P[\T\] excludes { Q[\T\] }`."

31. **:19**. "So beside `opr +(self, other: S)` in a trait `S`, a top-level `opr +(a: V, b: V)` for a subtype `V` of `S` is refused."
    - Kind: a lint hit (so_open), and register (passive voice).
    - Problem: The sentence opens with "So", and the passive voice hides the checker, which refuses the function.
    - Confidence: high.
    - Fix: restate. "For example, the checker refuses a top-level `opr +(a: V, b: V)` for a subtype `V` of a trait `S` that declares `opr +(self, other: S)`."

32. **:19**. The new rule, "A top-level function must not be more specific than a functional method of its name, also within one component", as a whole
    - Kind: a gotcha.
    - Problem: The rule gives no way out. A worker can declare a top-level operator over its own subtype of a library trait that declares the operator as a functional method, such as its own number type. That worker meets the refusal and must search for the form to write. `interpreter.md`:89 also gives no action.
    - Confidence: medium.
    - Fix: add the action that the writer intends, for example "Declare the operator as a functional method of `V`." Give the same action at `interpreter.md`:89.

33. **:19**. "`basic/components/source-code.tex:264-265`"
    - Kind: a claim that a worker could not check without a search.
    - Problem: The first citation in the same parenthesis starts at `Specification/`, and this one does not. A worker who reads it from the working directory finds nothing.
    - Confidence: low.
    - Fix: write `Specification/basic/components/source-code.tex:264-265`.

34. **:64**. "If no declaration of `f` applies to `f(g(x))` as written, `g(x)` takes as its expected type, in turn, each declaration's parameter type at its position (P-51)."
    - Kind: a lint hit (long25).
    - Problem: The sentence has 27 words, and "in turn" splits the verb from its object.
    - Confidence: high.
    - Fix: restate. "Suppose that no declaration of `f` applies to `f(g(x))` as written. Then `g(x)` takes each declaration's parameter type at that position as its expected type, one declaration at a time (P-51)."

35. **:70**. "conditional extension, an `extends` entry under a `where` clause of constraints `T extends SomeTrait` alone, which holds only where they hold;"
    - Kind: a lint hit (clause_stack), and a gotcha.
    - Problem: The clauses are stacked. The item also leaves out "binds no variable", which `compiler.md`:186 gives. So a worker can count an `extends` entry under `where [\E\] { E extends X }` as conditional, and the next list (F-255) says that the checker silently reads such an entry as unconditional.
    - Confidence: high.
    - Fix: restate. "conditional extension: an `extends` entry under a `where` clause that binds no variable and states only constraints of the form `T extends SomeTrait`. The type extends the parent only where the constraints hold;"

36. **:94**. "The fold covers, within size limits, the arithmetic operators, `^`, …"
    - Kind: a term that is not defined, and a gotcha.
    - Problem: The change replaced "`^` up to the exponent 4096" with "within size limits", which names no limit. A worker who tests a large power or a large numeral expression cannot tell whether it folds, and so whether the test needs a variable operand.
    - Confidence: high.
    - Fix: state the limits, as "`^` up to the exponent 4096", with any limit on the size of the operands of the other operators.

## 4. The undefined terms

- `tryatomic`: `interpreter.md`:37.
- `abort()`, `TryAtomicFailure`: `interpreter.md`:37.
- `ilk`, `ilkName`: `interpreter.md`:153.
- "the lower trait": `compiler.md`:177.
- "within size limits": `revival-changes.md`:94.

## 5. The gotchas

- `compiler.md`:97. A worker who tests a numeral coercion at a place whose type names a type parameter expects its output before the program's first line, and expects its raise to stop the program before `run()`.
- `library.md`:24 against `compiler.md`:97. A worker who tests a generic place at two instantiations expects one coercion run from one part and two runs from the other.
- `compiler.md`:150. A worker looks here for the compiled path's size departures and finds a lead-in with no size item. The worker also cannot tell what a compiled `nat` parameter of 2^31 or more gives.
- `SKILL.md`:124. A worker who writes a task inside an `atomic` block over a block-local variable takes that variable as untracked, but `compiler.md`:107 says that it is tracked.
- `revival-changes.md`:19 and `interpreter.md`:89. A worker whose top-level operator is refused under the new rule finds no form to write instead.
- `revival-changes.md`:70. A worker counts an `extends` entry under a `where` clause that binds a variable as conditional, and the checker silently reads it as unconditional (F-255).
- `revival-changes.md`:94. A worker cannot tell whether a large power folds, so the worker cannot tell whether a test needs a variable operand.
- `interpreter.md`:153. A worker who tests `ilkName` cannot choose between a plain test and an `XXX` test, and does not know what the compiled path gives.
- `interpreter.md`:37. A worker who writes a `tryatomic` test for both paths finds nothing about the compiled path.
- `interpreter.md`:43 and :45. A worker who looks up R-387 for one of the two defects can find the row of the other.

## 6. The count

36 flags: 13 high, 12 medium, 11 low. 8 lint hits, in 7 flags (25, 26, 28 with two hits, 30, 31, 34, 35).
